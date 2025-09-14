import pytest
from models.gemini import GeminiAdapter

def test_gemini_get_completion_success(mocker, monkeypatch):
    """Test successful completion from the Gemini adapter."""
    # Set the fake API key
    monkeypatch.setenv("GEMINI_API_KEY", "fake_key")

    # 1. Patch the global configuration to prevent it from running
    mock_configure = mocker.patch("models.gemini.genai.configure")

    # 2. Mock the response object that the model will eventually return
    mock_response = mocker.Mock()
    mock_response.text = "Hello from mock Gemini"

    # 3. Mock the chat session and its send_message method
    mock_chat = mocker.Mock()
    mock_chat.send_message.return_value = mock_response

    # 4. Mock the GenerativeModel class and its start_chat method
    mock_model = mocker.Mock()
    mock_model.start_chat.return_value = mock_chat
    mocker.patch("models.gemini.genai.GenerativeModel", return_value=mock_model)

    # 5. Now, create the adapter instance *after* all mocks are in place
    adapter = GeminiAdapter(model_name="gemini-pro")

    # 6. Call the method to be tested
    messages = [{"role": "user", "content": "Hello"}]
    response = adapter.get_completion(messages)

    # 7. Assert the results
    assert response == "Hello from mock Gemini"
    mock_configure.assert_called_once_with(api_key="fake_key")
    mock_model.start_chat.assert_called_once()
    mock_chat.send_message.assert_called_once()

def test_gemini_init_no_api_key(monkeypatch):
    """Test that the adapter raises an error if the API key is missing."""
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    with pytest.raises(ValueError, match="GEMINI_API_KEY environment variable not set"):
        GeminiAdapter()