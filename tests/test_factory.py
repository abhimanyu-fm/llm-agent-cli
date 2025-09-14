import pytest
from models.factory import get_model
from models.gemini import GeminiAdapter
from models.self_hosted import SelfHostedAdapter

def test_get_model_gemini(monkeypatch):
    """Test that the factory returns a GeminiAdapter."""
    monkeypatch.setenv("GEMINI_API_KEY", "test_key")
    model = get_model("gemini/gemini-pro")
    assert isinstance(model, GeminiAdapter)

def test_get_model_self_hosted(monkeypatch):
    """Test that the factory returns a SelfHostedAdapter."""
    monkeypatch.setenv("SELF_HOSTED_API_URL", "http://localhost:8080")
    model = get_model("self-hosted/Llama-3-8B")
    assert isinstance(model, SelfHostedAdapter)

def test_get_model_unknown_type():
    """Test that the factory raises an error for an unknown model type."""
    with pytest.raises(ValueError, match="Unknown model type: unknown"):
        get_model("unknown/model-name")

def test_get_model_invalid_identifier():
    """Test that the factory raises an error for a malformed identifier."""
    with pytest.raises(ValueError, match="Model identifier must be in the format"):
        get_model("invalid-identifier")
