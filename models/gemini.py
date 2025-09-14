import os
from typing import List, Dict
import google.generativeai as genai
from . import LanguageModel

class GeminiAdapter(LanguageModel):
    """Adapter for the Google Gemini API."""

    def __init__(self, model_name: str = "gemini-1.5-pro-latest"):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY environment variable not set.")
        
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel(model_name)

    def get_completion(self, messages: List[Dict[str, str]]) -> str:
        """Gets a completion from the Gemini API."""
        # The Gemini API uses a different format for messages, so we adapt it.
        # It expects a list of contents, not roles.
        # This is a simplified conversion; a real one would handle roles more robustly.
        history = []
        for message in messages:
            history.append({
                "role": message["role"],
                "parts": [message["content"]]
            })
        
        # The last message is the one we want to send now, previous are history
        current_message = history.pop()["parts"]

        chat = self.model.start_chat(history=history)
        response = chat.send_message(current_message)
        return response.text
