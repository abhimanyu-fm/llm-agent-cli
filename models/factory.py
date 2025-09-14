from . import LanguageModel
from .gemini import GeminiAdapter
from .self_hosted import SelfHostedAdapter

def get_model(model_identifier: str) -> LanguageModel:
    """
    Factory function to get the appropriate language model adapter.

    Args:
        model_identifier: A string identifying the model, 
                          e.g., 'gemini/gemini-1.5-pro-latest' or 
                          'self-hosted/Llama-3-8B-Instruct'.

    Returns:
        An instance of a LanguageModel adapter.
    """
    parts = model_identifier.split('/', 1)
    if len(parts) != 2:
        raise ValueError(
            "Model identifier must be in the format 'type/model_name', "
            "e.g., 'gemini/gemini-1.5-pro-latest'"
        )

    model_type, model_name = parts

    if model_type == "gemini":
        return GeminiAdapter(model_name=model_name)
    elif model_type == "self-hosted":
        return SelfHostedAdapter(model_name=model_name)
    else:
        raise ValueError(f"Unknown model type: {model_type}")
