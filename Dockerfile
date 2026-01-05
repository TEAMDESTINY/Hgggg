# 1. Stable Python version use kar rahe hain (3.10 stable hai dono ke liye)
FROM python:3.10-slim

# 2. Environment Variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV GIT_PYTHON_REFRESH=quiet

# 3. System Dependencies install karein
RUN apt-get update && apt-get install -y --no-install-recommends \
    git \
    ffmpeg \
    curl \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# 4. Working directory set karein
WORKDIR /app

# 5. Requirements copy karke install karein (Docker cache optimization)
COPY requirements.txt .
RUN pip install --no-cache-dir -U pip && \
    pip install --no-cache-dir -r requirements.txt

# 6. Pura code copy karein
COPY . .

# 7. Start script ko executable banayein
RUN chmod +x start

# 8. Container start hone par ye command chalegi
CMD ["bash", "start"]
