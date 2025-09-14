from abc import ABC, abstractmethod
from typing import List, Dict

class LanguageModel(ABC):
    """
    An abstract base class that defines the interface for a language model.
    """
    @abstractmethod
    def get_completion(self, messages: List[Dict[str, str]]) -> str:
        """
        Takes a list of messages and returns the model's response as a string.

        Args:
            messages: A list of message dictionaries, e.g., 
                      [{'role': 'user', 'content': 'Hello world'}]

        Returns:
            The language model's response as a string.
        """
        pass
