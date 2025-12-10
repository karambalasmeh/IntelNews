import os
from celery import Celery

# 1. ضبط إعدادات جانغو الافتراضية لبيئة سيليري
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

# 2. إنشاء نسخة التطبيق (App Instance)
app = Celery('config')

# 3. قراءة الإعدادات من ملف settings.py
# أي إعداد يبدأ بـ CELERY_ سيتم تحميله تلقائياً
app.config_from_object('django.conf:settings', namespace='CELERY')

# 4. البحث التلقائي عن المهام (Tasks) داخل كل تطبيق (App) في جانغو
app.autodiscover_tasks()

@app.task(bind=True)
def debug_task(self):
    print(f'Request: {self.request!r}')