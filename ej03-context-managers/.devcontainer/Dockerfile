# .devcontainer/Dockerfile
FROM python:3.12-slim

# Evitar prompts interactivos durante instalación de paquetes
ENV DEBIAN_FRONTEND=noninteractive

# Dependencias del sistema
RUN apt-get update && apt-get install -y \
    git \
    curl \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Directorio de trabajo
WORKDIR /workspace

# Instalar dependencias Python si existe requirements.txt
COPY requirements.txt* ./
RUN pip install --upgrade pip \
    && if [ -f requirements.txt ]; then pip install -r requirements.txt; fi