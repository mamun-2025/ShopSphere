
# 1. Python Base Image
FROM python:3.14-slim

# 2. Python Environment
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 3. Working Directory
WORKDIR /app

# 4. Install System Dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libpq-dev \
    libpango-1.0-0 \
    libpangoft2-1.0-0 \
    libharfbuzz0b \
    libffi-dev \
    libcairo2 \
    libgdk-pixbuf-2.0-0 \
    shared-mime-info \
    fonts-dejavu-core \
    && rm -rf /var/lib/apt/lists/*

# 5. Install Python Dependencies
COPY requirements.txt .

RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

# 6. Copy Project Files
COPY . .

# 7. Temporary Build Environment
RUN SECRET_KEY="temporary-build-only-key" \
    DEBUG="False" \
    DB_NAME="build_db" \
    DB_USER="build_user" \
    DB_PASSWORD="build_password" \
    DB_HOST="localhost" \
    DB_PORT="5432" \
    SSLCOMMERZ_STORE_ID="build-store-id" \
    SSLCOMMERZ_STORE_PASSWORD="build-store-password" \
    SSLCOMMERZ_IS_SANDBOX="True" \
    CLOUDINARY_CLOUD_NAME="build-cloud-name" \
    CLOUDINARY_API_KEY="build-api-key" \
    CLOUDINARY_API_SECRET="build-api-secret" \
    python manage.py collectstatic --noinput

# 8. Create Non-root User
RUN addgroup --system django \
    && adduser --system --ingroup django django \
    && mkdir -p /home/django/.cache/fontconfig \
    && chown -R django:django /app /home/django

# 9. Configure Fontconfig Cache
ENV HOME=/home/django
ENV XDG_CACHE_HOME=/home/django/.cache
ENV FONTCONFIG_CACHE_DIR=/home/django/.cache/fontconfig

USER django

# 10. Expose Application Port
EXPOSE 8000

# 11. Start Gunicorn
CMD ["sh", "-c", "exec gunicorn config.wsgi:application --bind 0.0.0.0:${PORT:-8000} --workers 2 --no-control-socket"]
