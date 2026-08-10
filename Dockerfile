FROM python:3.11-slim

# Install system dependencies including Vulkan & OpenMP libraries required by LiteRT C++ runtime
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    git \
    build-essential \
    libvulkan1 \
    libgomp1 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copy requirements & install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY . /app/

# Make entrypoint script executable
RUN chmod +x /app/entrypoint.sh

# Expose ADK Web UI (8000) and LiteRT-LM Server (9379)
EXPOSE 8000 9379

# Set default model environment variables
ENV LOCAL_MODEL_API_BASE="http://localhost:9379/v1"
ENV LOCAL_MODEL_API_KEY="litert"

# Run entrypoint script
ENTRYPOINT ["/app/entrypoint.sh"]
