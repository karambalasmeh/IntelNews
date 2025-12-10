from django.contrib import admin
from .models import NewsArticle, NewsSource, NewsCategory

@admin.register(NewsArticle)
class NewsArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'source', 'published_at', 'risk_level', 'is_processed')
    list_filter = ('risk_level', 'is_processed', 'source')
    search_fields = ('title', 'content')
    date_hierarchy = 'published_at'

@admin.register(NewsSource)
class NewsSourceAdmin(admin.ModelAdmin):
    list_display = ('name', 'website_url', 'reliability_index', 'is_active')

@admin.register(NewsCategory)
class NewsCategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)