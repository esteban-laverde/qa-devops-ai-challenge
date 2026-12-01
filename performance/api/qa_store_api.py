"""API local de prueba para el catalogo de QA Store (sin servicios externos)."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit

PRODUCTS = [
    {"id": 1, "name": "Samsung galaxy s6", "price": 360, "currency": "USD"},
    {"id": 2, "name": "Sony vaio i5", "price": 790, "currency": "USD"},
    {"id": 3, "name": "Iphone 6 32gb", "price": 790, "currency": "USD"},
    {"id": 4, "name": "Samsung galaxy s7", "price": 800, "currency": "USD"},
]


class CatalogServer(ThreadingHTTPServer):
    request_queue_size = 128
    daemon_threads = True


class CatalogHandler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def send_json(self, status, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = urlsplit(self.path).path
        if path == "/health":
            self.send_json(200, {"status": "ok"})
        elif path == "/api/products":
            self.send_json(200, {"products": PRODUCTS, "total": len(PRODUCTS)})
        else:
            self.send_json(404, {"error": "Endpoint not found"})

    def log_message(self, format, *args):
        # Evita alterar la medicion con impresiones por cada solicitud.
        pass


if __name__ == "__main__":
    with CatalogServer(("127.0.0.1", 8765), CatalogHandler) as server:
        print("QA Store API de prueba: http://127.0.0.1:8765/api/products", flush=True)
        print("Presione Ctrl+C para detener el servidor.", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\nServidor detenido.", flush=True)
