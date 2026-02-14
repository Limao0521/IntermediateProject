import http.server
from http.server import HTTPServer, BaseHTTPRequestHandler
import socketserver
import ssl
import os

PORT = 8082

Handler = http.server.SimpleHTTPRequestHandler

Handler.extensions_map = {
    '.manifest': 'text/cache-manifest',
    '.html': 'text/html',
    '.png': 'image/png',
    '.jpg': 'image/jpg',
    '.svg': 'image/svg+xml',
    '.css': 'text/css',
    '.js': 'application/x-javascript',
    '.wasm': 'application/wasm',
    '': 'application/octet-stream',  # Default
}

# Create HTTPS context with self-signed certificate
context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)

# Check if certificate exists, if not create one
cert_file = 'server.pem'
key_file = 'server.key'

if not os.path.exists(cert_file) or not os.path.exists(key_file):
    print("Generando certificado autofirmado...")
    os.system('openssl req -x509 -newkey rsa:4096 -keyout server.key -out server.pem -days 365 -nodes -subj "/CN=localhost"')

context.load_cert_chain(cert_file, key_file)

httpd = socketserver.TCPServer(("", PORT), Handler)
httpd.socket = context.wrap_socket(httpd.socket, server_side=True)

print(f"\n{'='*60}")
print(f"SERVIDOR CORRIENDO CON HTTPS")
print(f"{'='*60}")
print(f"URL LOCAL: https://localhost:{PORT}")
print(f"URL MÓVIL: https://192.168.10.3:{PORT}")
print(f"\n⚠️  IMPORTANTE: Safari pedirá confirmar el certificado")
print(f"   Toca 'Continue' en el aviso de seguridad")
print(f"\nPresiona Ctrl+C para detener")
print(f"{'='*60}\n")

httpd.serve_forever()
