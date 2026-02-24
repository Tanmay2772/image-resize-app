#------------------builder----------------------------------- 
#Use official Python image
FROM python:3.12-slim AS builder

#working dirctory
WORKDIR /app

# Install system dependencies for PyAudio
RUN apt-get update && apt-get install -y \
    build-essential \
    gcc \
    portaudio19-dev \
    && rm -rf /var/lib/apt/lists/*

#copy the requirements file
COPY requirements.txt .
#install requirements
# Install dependencies into a separate folder
RUN pip install --upgrade pip
RUN pip install --prefix=/install --no-cache-dir -r requirements.txt

#------------------final-----------------------------
FROM python:3.12-slim

WORKDIR /app

# Install runtime dependency only (no gcc)
RUN apt-get update && apt-get install -y \
    portaudio19-dev \
    && rm -rf /var/lib/apt/lists/*

#copy the app
COPY --from=builder /install /usr/local
COPY . .



# Run application
CMD ["python", "app.py"]

