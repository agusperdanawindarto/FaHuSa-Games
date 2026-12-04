"""Run FaHuSa locally; browser opens only after the server binds."""
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import webbrowser
import threading

root = Path(__file__).resolve().parent
handler = partial(SimpleHTTPRequestHandler, directory=str(root))
with ThreadingHTTPServer(("127.0.0.1", 8770), handler) as server:
    url = f"http://127.0.0.1:{server.server_port}/"
    print("FaHuSa Games:", url, "\nBiarkan jendela ini terbuka. Ctrl+C untuk berhenti.")
    threading.Timer(0.3, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
