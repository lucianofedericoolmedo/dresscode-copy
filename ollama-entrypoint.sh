#!/bin/sh
set -e

echo "Starting Ollama server in background..."
# Start the Ollama server in the background
ollama serve &
SERVER_PID=$!

echo "Waiting for Ollama server to be available..."
# Wait until the server responds on its API endpoint
until curl -s http://localhost:11434/api/tags > /dev/null; do
    sleep 1
done

echo "Ollama server is up. Pulling required models..."
MODELS="gemma2:2b"
for model in $MODELS; do
    echo "Pulling model: $model"
    ollama pull $model
done

echo "All models pulled. Bringing Ollama server to foreground..."
# Wait on the background server process so the container keeps running
wait $SERVER_PID
