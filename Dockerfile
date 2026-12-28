
# 1. Python Base Image 
FROM python:3.14-slim

# 2. Prevent Python from creating .pyc files
ENV PYTHONDONTWRITEBYTECODE=1

# 3. Show Python output immediately
ENV PYTHONUNBUFFERED=1

# 4. Set Container working directory
WORKDIR /app

# 5. Install system dependencies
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

# 6. Install Python dependecies
COPY requirements.txt .

RUN  pip install --no-cache-dir --upgrade pip \
   && pip install --no-cache-dir -r requirements.txt

# 7. Copy ShopSphere project files
COPY . .      

# 8. Expose Django application port
EXPOSE 8000

# 9. Start Django application
CMD [ "python", "manage.py", "runserver", "0.0.0.0:8000" ]

