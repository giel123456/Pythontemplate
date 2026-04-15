import http.server
import socket
import socketserver
import os
import time

PORT = 5000
os.chdir(os.path.dirname(os.path.abspath(__file__)))

class ReusableTCPServer(socketserver.TCPServer):
    allow_reuse_address = True

    def server_bind(self):
        self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        try:
            self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEPORT, 1)
        except AttributeError:
            pass
        self.socket.bind(self.server_address)
        self.server_address = self.socket.getsockname()

handler = http.server.SimpleHTTPRequestHandler
handler.log_message = lambda *a: None  # silence request logs

for attempt in range(10):
    try:
        with ReusableTCPServer(("0.0.0.0", PORT), handler) as httpd:
            print(f"Serving on port {PORT}", flush=True)
            httpd.serve_forever()
        break
    except OSError as e:
        if attempt < 9:
            print(f"Port busy, retrying in 2s... ({e})", flush=True)
            time.sleep(2)
        else:
            raise
