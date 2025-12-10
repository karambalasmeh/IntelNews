from django.shortcuts import render
from django.http import HttpRequest, HttpResponse
from .selectors import get_dashboard_statistics, get_latest_articles

def dashboard_view(request: HttpRequest) -> HttpResponse:
    # 1. جلب البيانات باستخدام الـ Selectors
    stats = get_dashboard_statistics()
    latest_news = get_latest_articles()
    
    # 2. تجهيز السياق (Context) للقالب
    context = {
        "stats": stats,
        "latest_news": latest_news,
        "page_title": "IntelNews | Threat Dashboard"
    }
    
    # 3. إرجاع القالب (Render)
    return render(request, "newstracker/dashboard.html", context)