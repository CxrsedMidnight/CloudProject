import importlib

def test_app_module_imports():
    module = importlib.import_module("app")
    assert module is not None

def test_flask_client_responds():
    module = importlib.import_module("app")
    flask_app = module.app
    flask_app.config["TESTING"] = True
    client = flask_app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"Achtergrond verwijderen" in response.data