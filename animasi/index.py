from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import webbrowser


PROJECT_DIR = Path(__file__).resolve().parent
PAGE_PATH = PROJECT_DIR / "index.html"


def main():
    if not PAGE_PATH.is_file():
        raise FileNotFoundError(f"Halaman Three.js tidak ditemukan: {PAGE_PATH}")

    handler = partial(SimpleHTTPRequestHandler, directory=str(PROJECT_DIR))
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    url = f"http://127.0.0.1:{server.server_port}/index.html"

    print("Membuka animasi Three.js di browser.")
    print(f"Alamat: {url}")
    print("Tekan Ctrl+C di terminal ini untuk menghentikan server.")
    webbrowser.open(url, new=2)

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer animasi dihentikan.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
