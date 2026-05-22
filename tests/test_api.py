import pytest
from fastapi.testclient import TestClient
from nftforensics.api.app import app

class TestAPI:
    def setup_method(self):
        self.client = TestClient(app)

    def test_status(self):
        resp = self.client.get("/api/status")
        assert resp.status_code == 200
        assert resp.json()["status"] == "healthy"

    def test_collections(self):
        resp = self.client.get("/api/collections")
        assert resp.status_code == 200
        assert len(resp.json()["collections"]) >= 8

    def test_reports(self):
        resp = self.client.get("/api/reports")
        assert resp.status_code == 200
