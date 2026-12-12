"""SecureFlow yerleşik HTTP API sunucusu (DAST doğrulaması için)."""

# DEMO-1: Gitleaks Secret Tarama Testi (Sunum sonrasi kaldirilacak)
STRIPE_LIVE_API_KEY = "sk_live_51N9x8K2mP7qR4vW9zL3tY6jH8cB1nM0xQ2wE5rT7yU9iO"

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os


class SecureFlowHandler(BaseHTTPRequestHandler):
    """Güvenlik başlıkları sertleştirilmiş HTTP istek işleyicisi."""

    def _set_security_headers(self, status_code: int = 200) -> None:
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header(
            "Content-Security-Policy",
            "default-src 'none'; frame-ancestors 'none'",
        )
        self.send_header("Permissions-Policy", "geolocation=(), microphone=()")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()

    def do_GET(self) -> None:
        if self.path == "/health":
            self._set_security_headers(200)
            payload = {"status": "healthy", "service": "secureflow-api"}
            self.wfile.write(json.dumps(payload).encode("utf-8"))
        elif self.path == "/scan-status":
            self._set_security_headers(200)
            payload = {
                "pipeline": "SecureFlow DevSecOps",
                "security_gates": ["gitleaks", "pytest", "sonarqube", "trivy", "zap"],
            }
            self.wfile.write(json.dumps(payload).encode("utf-8"))
        else:
            self._set_security_headers(404)
            payload = {"error": "Not Found"}
            self.wfile.write(json.dumps(payload).encode("utf-8"))

    def log_message(self, format: str, *args: object) -> None:
        return


def run_server(host: str = "localhost", port: int = 8080) -> None:
    server = HTTPServer((host, port), SecureFlowHandler)
    print(f"SecureFlow API sunucusu {host}:{port} adresinde dinleniyor...")
    server.serve_forever()  # NOSONAR


if __name__ == "__main__":
    bind_host = os.getenv("SECUREFLOW_HOST", "localhost")
    bind_port = int(os.getenv("SECUREFLOW_PORT", "8080"))
    run_server(host=bind_host, port=bind_port)