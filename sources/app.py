"""Kalkulator web kecil. Memakai calc.add2 dari Proyek Pertama, tanpa library tambahan."""
import html
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

import calc

PORT = 8000
MAX_LEN = 50

PAGE = """<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Kalkulator CI/CD</title>
<style>
  body {{ font-family: system-ui, sans-serif; background: #0f172a; color: #e2e8f0;
         display: grid; place-items: center; min-height: 100vh; margin: 0; }}
  main {{ background: #1e293b; padding: 2rem; border-radius: 1rem; width: min(80vw, 22rem); }}
  input, button {{ width: 100%; box-sizing: border-box; padding: .7rem; margin-top: .6rem;
                  border-radius: .5rem; border: 0; font-size: 1rem; }}
  button {{ background: #38bdf8; cursor: pointer; font-weight: 600; }}
</style>
</head>
<body>
<main>
  <h1>Kalkulator CI/CD</h1>
  <p>Di-deploy oleh Jenkins ke Amazon EC2.</p>
  <form method="get" action="/">
    <input name="x" placeholder="Nilai pertama" value="{x}" maxlength="50" required>
    <input name="y" placeholder="Nilai kedua" value="{y}" maxlength="50" required>
    <button type="submit">Jumlahkan</button>
  </form>
  {result}
</main>
</body>
</html>
"""


def render_page(x="", y=""):
    result = ""
    if x and y:
        result = f"<h2>Hasil: {html.escape(str(calc.add2(x, y)))}</h2>"
    return PAGE.format(x=html.escape(x), y=html.escape(y), result=result)


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlparse(self.path)
        if url.path == "/health":
            self.reply("OK", "text/plain")
        elif url.path == "/":
            query = parse_qs(url.query)
            x = query.get("x", [""])[0][:MAX_LEN]
            y = query.get("y", [""])[0][:MAX_LEN]
            self.reply(render_page(x, y), "text/html")
        else:
            self.send_error(404)

    def reply(self, body, content_type):
        data = body.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", f"{content_type}; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, format, *args):
        # Sengaja tanpa alamat IP pengunjung, karena log ini ikut dikirim ke reviewer
        print("[calc-app]", format % args, flush=True)


def main():
    print(f"[calc-app] berjalan di port {PORT}", flush=True)
    ThreadingHTTPServer(("0.0.0.0", PORT), Handler).serve_forever()


if __name__ == "__main__":
    main()
