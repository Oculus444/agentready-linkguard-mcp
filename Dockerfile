FROM python:3.12-slim
WORKDIR /app
COPY mcp_server.py /app/mcp_server.py
ENTRYPOINT ["python3", "/app/mcp_server.py"]
