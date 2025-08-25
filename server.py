# server.py

from http.server import SimpleHTTPRequestHandler, HTTPServer

HOST = "localhost"
PORT = 8000

class MyHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        # Custom behavior can be added here
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(b"<h1>Hello, World!</h1>")

if __name__ == "__main__":
    server = HTTPServer((HOST, PORT), MyHandler)
    print(f"Serving on http://{HOST}:{PORT}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down server.")
        server.server_close()
