import http.server
import json

class WebhookHandler(http.server.BaseHTTPRequestHandler):
    def do_POST(self):
       content_length = int(self.headers.get("content-length"))
       body =  self.rfile.read(content_length)
       data = json.loads(body.decode('UTF-8'))
       event = self.headers.get('X-GitHub-Event')
       print("\n🔔 WEBHOOK RECEIVED!")
       print(f"\n📩 Received Event: {event}")
      

       self.send_response(200)
       self.send_header("Content-Type", "Application/json")
       self.end_headers()
       self.wfile.write(json.dumps({"status" : "received"}).encode())
    
    
    def do_GET(self):
       self.send_response(200)
       self.send_header("Content-type", "text/html")
       self.end_headers()

    
    def log_message(self, format, *args):
        pass

PORT = 8000
server = http.server.HTTPServer(("0.0.0.0", PORT), WebhookHandler)

print(f"🚀 Server running on port {PORT}")
server.serve_forever()


####3  cloudflared tunnel --url http://localhost:8000 - get url from here and add it to ur github repo in settings -> webhooks -> add webhook -> payload url