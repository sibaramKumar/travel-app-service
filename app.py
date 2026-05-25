from http.server import HTTPServer, BaseHTTPRequestHandler
import json

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.end_headers()
        response = {"message": "Hello World from Travel App!"}
        self.wfile.write(json.dumps(response).encode())

    def log_message(self, format, *args):
        print(f"Request received: {args}")

print("Server starting on port 8080...")
HTTPServer(("", 8080), Handler).serve_forever()
