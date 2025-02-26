FROM ollama/ollama:latest
RUN apt-get update && apt-get install -y curl && rm -rf /var/lib/apt/lists/*

ARG APP_HOME=/app
WORKDIR ${APP_HOME}
COPY ./compose/local/ollama/* ${APP_HOME}

# Start the server, wait for it to be ready, pull models, then kill the server
RUN ollama serve & \
    server_pid=$!; \
    echo "Waiting for Ollama server to be ready..."; \
    # Wait until the API endpoint responds
    until curl -s http://localhost:11434/api/tags; do \
      sleep 1; \
    done; \
    echo "Server ready. Pulling models..."; \
    # ollama pull gemma2:2b; \
    ollama create moondream-fashion -f ./moondream-modelfile

# TODO: figure out if this is needed
# Copy the pre-pulled models to a safe location in the image
RUN cp -R /root/.ollama /prebuilt-models
RUN wait $server_pid
