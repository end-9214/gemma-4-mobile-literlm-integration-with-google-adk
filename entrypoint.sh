#!/bin/bash
set -e

echo "===================================================="
echo " Starting LiteRT-LM OpenAI Server on port 9379..."
echo "===================================================="

# Start LiteRT-LM server in background
litert-lm serve --port 9379 &
SERVER_PID=$!

# Wait for LiteRT server to become ready
echo "Waiting for LiteRT-LM model server at http://localhost:9379/v1/models..."
until curl -s http://localhost:9379/v1/models > /dev/null 2>&1; do
    sleep 2
done

echo "✅ LiteRT-LM model server is UP and READY!"

echo "===================================================="
echo " Starting Google ADK Web UI on port 8000..."
echo " Access in browser at: http://<your-host-ip>:8000"
echo "===================================================="

# Run ADK Web UI in foreground
exec adk web --host 0.0.0.0 --port 8000 ./
