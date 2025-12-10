from django.db.models import Count, Q
from typing import Dict, List, Any
from .models import NewsArticle

def get_dashboard_statistics() -> Dict[str, Any]:
    """
    تجميع إحصائيات سريعة للداشبورد.
    تفصل منطق الحساب عن العرض.
    """
    total_articles = NewsArticle.objects.count()
    
    # حساب عدد التهديدات الحرجة والعالية
    # نستخدم aggregate لتقليل عدد الاستعلامات (Query Optimization)
    risk_stats = NewsArticle.objects.aggregate(
        critical_count=Count('id', filter=Q(risk_level=NewsArticle.RiskLevel.CRITICAL)),
        high_count=Count('id', filter=Q(risk_level=NewsArticle.RiskLevel.HIGH)),
        processed_count=Count('id', filter=Q(is_processed=True))
    )
    
    return {
        "total": total_articles,
        "critical": risk_stats['critical_count'],
        "high": risk_stats['high_count'],
        "processed": risk_stats['processed_count'],
        "pending": total_articles - risk_stats['processed_count']
    }

def get_latest_articles(limit: int = 20) -> List[NewsArticle]:
    """
    جلب آخر الأخبار مع البيانات المرتبطة (Source) لتقليل استعلامات N+1
    """
    return NewsArticle.objects.select_related('source').order_by('-published_at')[:limit]