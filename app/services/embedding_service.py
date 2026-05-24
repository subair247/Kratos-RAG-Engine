import os
import json
import urllib.request
from app.utils.logger import logger

class EmbeddingService:
    def __init__(self):
        self.api_key = "AIzaSyCPKEdw_v54wOD5inI91wSeLurv5jwLNJw"
        self.url = f"https://generativelanguage.googleapis.com/v1beta/models/text-embedding-004:embedContent?key={self.api_key}"

    def generate_embedding(self, text: str) -> list[float]:
        try:
            payload = {
                "model": "models/text-embedding-004",
                "content": {
                    "parts": [
                        {
                            "text": str(text)
                        }
                    ]
                }
            }
            data = json.dumps(payload).encode("utf-8")
            
            request = urllib.request.Request(
                self.url,
                data=data,
                headers={"Content-Type": "application/json"},
                method="POST"
            )
            
            with urllib.request.urlopen(request, timeout=10) as response:
                result = json.loads(response.read().decode("utf-8"))
                return result["embedding"]["values"]
        except Exception as e:
            logger.error(f"Failed to generate embedding vector via HTTP: {str(e)}")
            raise e