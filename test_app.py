import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

class TestPingEndpoint:
    def test_ping_returns_200(self, client):
        response = client.get('/ping')
        assert response.status_code == 200

    def test_ping_returns_pong(self, client):
        response = client.get('/ping')
        assert response.data.decode() == 'pong'

class TestHealthEndpoint:
    def test_health_returns_200(self, client):
        response = client.get('/health')
        assert response.status_code == 200

    def test_health_returns_json(self, client):
        response = client.get('/health')
        assert response.content_type == 'application/json'

    def test_health_contains_status(self, client):
        response = client.get('/health')
        json_data = response.get_json()
        assert 'status' in json_data

    def test_health_contains_timestamp(self, client):
        response = client.get('/health')
        json_data = response.get_json()
        assert 'timestamp' in json_data

    def test_health_status_is_healthy(self, client):
        response = client.get('/health')
        json_data = response.get_json()
        assert json_data['status'] == 'healthy'

    def test_health_timestamp_is_iso_format(self, client):
        response = client.get('/health')
        json_data = response.get_json()
        timestamp = json_data['timestamp']
        assert timestamp.endswith('Z')
        assert 'T' in timestamp