# 1. Base Image: Python 3.10 Slim (Lightweight & Fast)
FROM python:3.10-slim

# 2. Set Environment Variables
# يمنع بايثون من كتابة ملفات pyc (غير ضرورية في الـ container)
ENV PYTHONDONTWRITEBYTECODE 1
# يضمن ظهور الـ Logs فوراً بدون تخزين مؤقت
ENV PYTHONUNBUFFERED 1

# 3. Set Work Directory inside the container
WORKDIR /app

# 4. Install System Dependencies
# بنحتاج libpq-dev عشان الـ Postgres Driver يشتغل صح
RUN apt-get update && apt-get install -y \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# 5. Install Python Dependencies
COPY requirements.txt /app/
RUN pip install --upgrade pip && pip install -r requirements.txt

# 6. Copy Project Code
COPY . /app/

# 7. Entrypoint (رح نكتبه لاحقاً لتشغيل السيرفر)
# حالياً رح نخليه يفتح Shell افتراضي
CMD ["python3"]