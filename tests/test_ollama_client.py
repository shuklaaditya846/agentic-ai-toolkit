import pytest
from src.services.ollama_client import OllamaClient

ollama_client = OllamaClient()

def test_get_all_models(mocker):
    mock_response = [{"name": "model1"}, {"name": "model2"}]
    mocker.patch('src.services.ollama_client.requests.get', return_value=mock_response)
    
    models = ollama_client.get_all_models()
    assert models == mock_response

def test_start_model(mocker):
    model_name = "model1"
    mock_response = {"status": "success", "model": model_name}
    mocker.patch('src.services.ollama_client.requests.post', return_value=mock_response)
    
    response = ollama_client.start_model(model_name)
    assert response == mock_response
    assert response['model'] == model_name