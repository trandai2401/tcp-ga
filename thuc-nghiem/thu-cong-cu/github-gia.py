import http.server, json, time
class H(http.server.BaseHTTPRequestHandler):
    def do_POST(s):
        b = json.loads(s.rfile.read(int(s.headers["Content-Length"])))
        open("/out/api.log", "a").write(f"{time.time():.1f} {s.path} {b['state']} {b['description']}\n")
        s.send_response(201); s.end_headers()
    def log_message(s, *a): pass
http.server.HTTPServer(("127.0.0.1", 8099), H).serve_forever()
