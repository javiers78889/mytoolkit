FROM python:3.11-slim

# 2. Instalar dependencias del sistema
RUN apt-get update && apt-get install -y \
    ffmpeg \
    curl \
    gnupg \
    && rm -rf /var/lib/apt/lists/*

# 3. Instalar Node.js (para JS runtime de yt-dlp)
RUN curl -fsSL https://deb.nodesource.com/setup_20.x | bash - \
    && apt-get install -y nodejs \
    && node -v \
    && npm -v

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt


COPY . . 

EXPOSE 8000

CMD ["uvicorn","main:app","--host","0.0.0.0","--port","8000"]