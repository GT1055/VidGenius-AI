# VidGenius AI - Production Docker Configuration
FROM python:3.11-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV ENVIRONMENT=production

# Set work directory
WORKDIR /app

# Install system dependencies
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        build-essential \
        curl \
        libpq-dev \
        libglib2.0-0 \
        libgomp1 \
        ffmpeg \
        && rm -rf /var/lib/apt/lists/*

# Install Python dependencies with AGGRESSIVE numpy fix for cache busting
COPY requirements.txt .
# Force cache bust for dependencies to ensure fresh install
RUN echo "Cache bust: $(date)" > /tmp/cache_bust.txt && \
    pip install --no-cache-dir --upgrade pip && \
    pip uninstall -y numpy opencv-python opencv-python-headless || true && \
    pip install --no-cache-dir --force-reinstall "numpy==1.25.2" && \
    pip install --no-cache-dir --force-reinstall --no-deps opencv-python-headless==4.8.1.78 && \
    pip install --no-cache-dir fastapi==0.104.1 uvicorn==0.24.0 sqlalchemy==2.0.23 psycopg2-binary==2.9.8 alembic==1.12.1 && \
    pip install --no-cache-dir redis==5.0.1 python-multipart==0.0.6 python-jose[cryptography]==3.3.0 passlib[bcrypt]==1.7.4 python-decouple==3.8 && \
    pip install --no-cache-dir openai==1.3.6 httpx==0.25.2 requests==2.31.0 aiohttp==3.12.15 boto3==1.40.29 && \
    pip install --no-cache-dir pydantic[email]==2.5.0 pydantic-settings==2.1.0 python-dotenv==1.0.0 celery==5.3.4 && \
    pip install --no-cache-dir --no-deps librosa==0.10.1 soundfile==0.12.1 pydub==0.25.1 audioread==3.0.1 Pillow==10.1.0 scipy==1.11.4 statsmodels==0.14.0 pandas==2.1.3 scikit-learn==1.3.2

# Copy project
COPY . .

# Create non-root user
RUN adduser --disabled-password --gecos '' appuser && chown -R appuser /app
USER appuser

# Expose port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

# Run application
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "4"]