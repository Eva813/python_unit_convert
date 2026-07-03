"""Simple HTTP server to serve frontend files on port 3000."""

import http.server
import socketserver
import os
from pathlib import Path

# Set port
PORT = 3000

# Change to frontend directory
FRONTEND_DIR = Path(__file__).parent.absolute()
os.chdir(FRONTEND_DIR)

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    """Custom request handler to serve index.html for root and routes."""

    def do_GET(self):
        # If requesting root, serve index.html
        if self.path == '/':
            self.path = '/index.html'
        # If path doesn't have extension, treat as route and serve index.html
        elif '.' not in self.path.split('/')[-1]:
            self.path = '/index.html'

        return super().do_GET()

    def end_headers(self):
        # Add CORS headers to allow requests from backend
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        return super().end_headers()


if __name__ == '__main__':
    print(f"Starting frontend server on http://127.0.0.1:{PORT}")
    print(f"Open browser and visit: http://127.0.0.1:{PORT}")
    print("Press Ctrl+C to stop server\n")

    with socketserver.TCPServer(('127.0.0.1', PORT), MyHTTPRequestHandler) as httpd:
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")
