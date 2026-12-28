import os
import socket
from flask import Flask, jsonify

app = Flask(__name__)

@app.get("/")
def home():
    return jsonify(
        message="Hello from Azure DevOps Playground",
        environment=os.getenv("APP_ENV", "local"),
        version="v2",
        instance=socket.gethostname(),
    )

@app.get("/health")
def health():
    return jsonify(status="healthy")

@app.get("/message")
def message():
    endpoint = os.getenv("COSMOS_ENDPOINT")
    key = os.getenv("COSMOS_KEY")
    if not endpoint or not key:
        return jsonify(message="Cosmos DB is not connected yet")

    from azure.cosmos import CosmosClient

    try:
        with CosmosClient(endpoint, credential=key) as client:
            container = client.get_database_client("playground").get_container_client("messages")
            item = container.read_item(item="demo", partition_key="demo")
        return jsonify(message=item["message"])
    except Exception:
        app.logger.error("Cosmos DB read failed")
        return jsonify(error="Database unavailable"), 503

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8080)