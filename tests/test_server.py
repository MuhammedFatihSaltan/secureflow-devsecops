"""SecureFlow HTTP API uç noktaları ve güvenlik başlıkları birim testleri."""

import json
import threading
import urllib.error
import urllib.request
from http.server import HTTPServer

import pytest

from secureflow.server import SecureFlowHandler


@pytest.fixture()
def live_server():
    server = HTTPServer(("127.0.0.1", 0), SecureFlowHandler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield f"http://127.0.0.1:{port}"
    server.shutdown()
    server.server_close()


def test_health_endpoint_and_security_headers(live_server: str) -> None:
    with urllib.request.urlopen(f"{live_server}/health") as response:
        assert response.status == 200
        body = json.loads(response.read().decode("utf-8"))
        assert body["status"] == "healthy"
        assert response.headers["X-Content-Type-Options"] == "nosniff"
        assert response.headers["X-Frame-Options"] == "DENY"
        assert "default-src 'none'" in response.headers["Content-Security-Policy"]


def test_scan_status_endpoint(live_server: str) -> None:
    with urllib.request.urlopen(f"{live_server}/scan-status") as response:
        assert response.status == 200
        body = json.loads(response.read().decode("utf-8"))
        assert "zap" in body["security_gates"]


def test_not_found_endpoint(live_server: str) -> None:
    with pytest.raises(urllib.error.HTTPError) as exc_info:
        urllib.request.urlopen(f"{live_server}/unknown")
    assert exc_info.value.code == 404