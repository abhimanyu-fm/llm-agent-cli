import os
import requests
from typing import List, Dict
from . import LanguageModel

class SelfHostedAdapter(LanguageModel):
    """Adapter for a self-hosted OpenAI-compatible API."""

    def __init__(self, model_name: str):
        self.api_url = os.getenv("SELF_HOSTED_API_URL")
        if not self.api_url:
            raise ValueError("SELF_HOSTED_API_URL environment variable not set.")
        
        self.model_name = model_name

    def get_completion(self, messages: List[Dict[str, str]]) -> str:
        """Gets a completion from the self-hosted endpoint."""
        try:
            response = requests.post(
                f"{self.api_url}/v1/chat/completions",
                json={
                    "model": self.model_name,
                    "messages": messages,
                    "temperature": 0.7,
                },
                headers={"Content-Type": "application/json"}
            )
            response.raise_for_status()  # Raise an exception for bad status codes
            return response.json()["choices"][0]["message"]["content"]
        except requests.exceptions.RequestException as e:
            return f"Error connecting to self-hosted model: {e}"
