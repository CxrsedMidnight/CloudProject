import importlib

def test_app_module_imports():
    module = importlib.import_module("app.app")
    assert module is not None

def test_flask_client_responds():
    module = importlib.import_module("app.app")
    client = module.app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"Achtergrond verwijderen" in response.data

#Test