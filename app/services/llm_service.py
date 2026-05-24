import os
import json
import urllib.request
from app.utils.logger import logger

class LLMService:
    def __init__(self):
        self.api_key = "AIzaSyCPkEdw_v54wOD5inI91wSeLurv5jwLNJw"
        self.url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={self.api_key}"

    def execute_generation(self, system_prompt: str, user_question: str) -> str:
        try:
            
            payload = {
                "contents": [
                    {
                        "role": "user",
                        "parts": [
                            {"text": f"{system_prompt}\n\nUser Question: {user_question}"}
                        ]
                    }
                ],
                "generationConfig": {
                    "temperature": 0.2,
                    "topP": 0.95,
                    "maxOutputTokens": 1024
                }
            }
            
            data = json.dumps(payload).encode("utf-8")
            
            request = urllib.request.Request(
                self.url,
                data=data,
                headers={"Content-Type": "application/json"},
                method="POST"
            )
            
            with urllib.request.urlopen(request, timeout=15) as response:
                result = json.loads(response.read().decode("utf-8"))
                return result["candidates"][0]["content"]["parts"][0]["text"]
        except Exception as e:
            logger.error(f"LLM Generation network exception: {str(e)}")
            raise e