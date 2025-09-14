import pytest
import requests
from models.self_hosted import SelfHostedAdapter

@pytest.fixture
def adapter(monkeypatch):
    """Provides a SelfHostedAdapter instance with a mocked URL."""
    monkeypatch.setenv("SELF_HOSTED_API_URL", "http://fake-url.com")
    return SelfHostedAdapter(model_name="test-model")

def test_self_hosted_get_completion_success(adapter, mocker):
    """Test successful completion from the self-hosted adapter."""
    # Mock the response from requests.post
    mock_response = mocker.Mock()
    mock_response.json.return_value = {
        "choices": [
            {"message": {"content": "Hello from the mock model"}}
        ]
    }
    mock_response.raise_for_status.return_value = None
    mocker.patch("requests.post", return_value=mock_response)

    messages = [{"role": "user", "content": "Hello"}]
    response = adapter.get_completion(messages)

    assert response == "Hello from the mock model"
    requests.post.assert_called_once()

def test_self_hosted_get_completion_api_error(adapter, mocker):
    """Test handling of an API error (e.g., 500 status)."""
    mock_response = mocker.Mock()
    mock_response.raise_for_status.side_effect = requests.exceptions.HTTPError("API Error")
    mocker.patch("requests.post", return_value=mock_response)

    messages = [{"role": "user", "content": "Hello"}]
    response = adapter.get_completion(messages)

    assert "Error connecting to self-hosted model" in response

def test_self_hosted_get_completion_connection_error(adapter, mocker):
    """Test handling of a connection error."""
    mocker.patch("requests.post", side_effect=requests.exceptions.ConnectionError("Connection failed"))

    messages = [{"role": "user", "content": "Hello"}]
    response = adapter.get_completion(messages)

    assert "Error connecting to self-hosted model" in response
