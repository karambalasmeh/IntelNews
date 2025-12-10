import uuid
from django.db import models
from django.utils.translation import gettext_lazy as _

class TimeStampedModel(models.Model):
    """
    Abstract base model that provides self-updating
    'created_at' and 'updated_at' fields.
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class NewsCategory(TimeStampedModel):
    """
    Dimension Table: التصنيفات (سياسة، أمن سيبراني، اقتصاد)
    """
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)

    class Meta:
        verbose_name_plural = "News Categories"

    def __str__(self):
        return self.name


class NewsSource(TimeStampedModel):
    """
    Dimension Table: المصادر (CNN, BBC, DarkWeb Forum)
    """
    name = models.CharField(max_length=200)
    website_url = models.URLField(unique=True)
    # تقييم مصداقية المصدر من 0.0 إلى 1.0
    reliability_index = models.DecimalField(
        max_digits=3, 
        decimal_places=2, 
        default=0.50,
        help_text="0.0 (Fake News) to 1.0 (Trusted)"
    )
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class NewsArticle(TimeStampedModel):
    """
    Fact Table: الخبر نفسه مع نتائج التحليل
    """
    class RiskLevel(models.TextChoices):
        LOW = 'LOW', _('Low Risk')
        MEDIUM = 'MEDIUM', _('Medium Risk')
        HIGH = 'HIGH', _('High Risk')
        CRITICAL = 'CRITICAL', _('Critical Threat')

    # 1. العلاقات (Relations)
    source = models.ForeignKey(NewsSource, on_delete=models.CASCADE, related_name='articles')
    categories = models.ManyToManyField(NewsCategory, related_name='articles', blank=True)

    # 2. البيانات الأساسية (Basic Data)
    title = models.CharField(max_length=500)
    content = models.TextField()
    author = models.CharField(max_length=200, blank=True, null=True)
    url = models.URLField(unique=True, db_index=True) # Index for faster lookup
    published_at = models.DateTimeField()
    image_url = models.URLField(blank=True, null=True)

    # 3. بيانات التحليل الذكي (AI Analysis Columns)
    is_processed = models.BooleanField(default=False)
    
    # تحليل المشاعر: -1.0 (سلبي جداً) إلى +1.0 (إيجابي جداً)
    sentiment_score = models.DecimalField(max_digits=4, decimal_places=3, null=True, blank=True)
    
    # مستوى الخطر (محسوب بناء على الكلمات المفتاحية والمشاعر)
    risk_level = models.CharField(
        max_length=20, 
        choices=RiskLevel.choices, 
        default=RiskLevel.LOW,
        db_index=True
    )
    
    # تخزين الكلمات المفتاحية المستخرجة كـ JSON
    keywords = models.JSONField(default=list, blank=True)

    # تخزين أي بيانات خام إضافية
    metadata = models.JSONField(default=dict, blank=True)

    class Meta:
        ordering = ['-published_at'] # الأحدث أولاً
        indexes = [
            models.Index(fields=['risk_level', 'published_at']), # لتسريع فلترة الأخبار الخطيرة
        ]

    def __str__(self):
        return f"[{self.risk_level}] {self.title[:50]}..."