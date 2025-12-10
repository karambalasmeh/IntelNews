import requests
import xml.etree.ElementTree as ET
from celery import shared_task
from django.utils import timezone
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer

# استيراد المودلز (لاحظ النقطة . تعني من نفس المجلد الحالي)
from .models import NewsArticle, NewsSource, NewsCategory

# ---------------------------------------------------------
# NLTK Setup
# تحميل ملفات اللغة الخاصة بـ VADER إذا لم تكن موجودة
# ---------------------------------------------------------
try:
    nltk.data.find('vader_lexicon')
except LookupError:
    nltk.download('vader_lexicon')


@shared_task
def fetch_tech_news():
    """
    Task 1: سحب الأخبار من RSS وتخزينها كـ Raw Data
    """
    rss_url = "http://rss.cnn.com/rss/edition_technology.rss"
    print(f"📡 Starting to fetch news from: {rss_url}")
    
    try:
        # جلب البيانات
        response = requests.get(rss_url, timeout=10)
        response.raise_for_status()
        
        # تحليل ملف XML
        root = ET.fromstring(response.content)
        
        # التأكد من وجود المصدر والتصنيف
        source, _ = NewsSource.objects.get_or_create(
            name="CNN Tech",
            defaults={
                "website_url": "https://edition.cnn.com/business/tech",
                "reliability_index": 0.90
            }
        )
        category, _ = NewsCategory.objects.get_or_create(name="Technology")

        articles_added = 0
        
        # الدوران على عناصر الخبر
        for item in root.findall('./channel/item'):
            title = item.find('title').text
            link = item.find('link').text
            description = item.find('description').text if item.find('description') is not None else ""
            
            # منع التكرار: إذا الرابط موجود، تخطاه
            if NewsArticle.objects.filter(url=link).exists():
                continue
                
            # إنشاء الخبر
            article = NewsArticle.objects.create(
                title=title,
                content=description,
                url=link,
                source=source,
                published_at=timezone.now(),
                risk_level='LOW',
                is_processed=False
            )
            article.categories.add(category)
            articles_added += 1
            
            # 🔥 Chaining: استدعاء محلل الـ AI فوراً لهذا الخبر
            analyze_article_ai.delay(article.id)

        return f"✅ Fetched and saved {articles_added} new articles."

    except Exception as e:
        return f"❌ Error fetching news: {str(e)}"


@shared_task
def analyze_article_ai(article_id):
    """
    Task 2: تحليل الخبر باستخدام Real AI (NLTK VADER)
    """
    print(f"🤖 Real AI: Analyzing article {article_id}...")
    
    try:
        article = NewsArticle.objects.get(id=article_id)
        
        # 1. دمج العنوان والمحتوى للتحليل
        full_text = f"{article.title} {article.content}"
        
        # 2. تحليل المشاعر (Sentiment Analysis)
        analyzer = SentimentIntensityAnalyzer()
        scores = analyzer.polarity_scores(full_text)
        compound_score = scores['compound']  # من -1 (سلبي) إلى +1 (إيجابي)
        
        # 3. البحث عن كلمات مفتاحية خطيرة
        security_keywords = [
            'breach', 'hack', 'attack', 'vulnerability', 'ransomware', 
            'malware', 'leak', 'database', 'cyber', 'risk', 'warning',
            'spyware', 'phishing', 'ddos', 'botnet'
        ]
        
        found_keywords = [word for word in security_keywords if word in full_text.lower()]
        
        # 4. منطق اتخاذ القرار (Risk Logic)
        risk_level = NewsArticle.RiskLevel.LOW
        
        # إذا وجدنا أكثر من كلمة خطيرة، والسكور سلبي -> Critical
        if len(found_keywords) >= 2 and compound_score < -0.5:
            risk_level = NewsArticle.RiskLevel.CRITICAL
        # إذا وجدنا كلمة واحدة أو السكور سلبي نوعاً ما -> High
        elif len(found_keywords) >= 1 or compound_score < -0.3:
            risk_level = NewsArticle.RiskLevel.HIGH
        # إذا السكور سلبي بسيط -> Medium
        elif compound_score < -0.1:
            risk_level = NewsArticle.RiskLevel.MEDIUM
            
        # 5. تحديث وحفظ الخبر
        article.risk_level = risk_level
        article.sentiment_score = compound_score
        article.keywords = found_keywords
        article.is_processed = True
        article.save()
        
        return f"✅ Analyzed: {article.title[:20]}... | Risk: {risk_level} | Score: {compound_score}"
        
    except NewsArticle.DoesNotExist:
        return "❌ Article not found!"