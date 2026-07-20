#!/usr/bin/env python
from http.server import HTTPServer, BaseHTTPRequestHandler
import urllib.parse
import html

class ServerAman(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()

        jalur = urllib.parse.urlparse(self.path)
        parameter = urllib.parse.parse_qs(jalur.query)
        nama_raw = parameter.get('nama', ['Tamu'])[0]
        
        # 'html.escape' adalah perisai kita. 
        # Dia mengubah <script> menjadi &lt;script&gt; sehingga tidak bisa jalan.
        nama_user = html.escape(urllib.parse.unquote(nama_raw))

        halaman_html = f"""
        <html>
        <head>
            <title>Lab XSS - PT Bug Hunt (Aman)</title>
            <style>
                body {{ font-family: sans-serif; }}
                .wadah {{ background: #e0ffe0; padding: 20px; border: 2px solid green; }}
            </style>
        </head>
        <body>
            <div class="wadah">
                <h2>Selamat Datang di Lab Simulasi XSS (Versi Aman)</h2>
                <hr>
                <p>Halo, {nama_user}! Senang melihatmu kembali.</p>
                <form method="GET">
                    <input type="text" name="nama">
                    <button type="submit">Kirim</button>
                </form>
            </div>
        </body>
        </html>
        """
        self.wfile.write(halaman_html.encode())

def jalankan_server():
    alamat = ('', 8080)
    server = HTTPServer(alamat, ServerAman)
    print("🟢 Sirkuit Lab XSS (Mode AMAN) berhasil dinyalakan!")
    print("🌐 Akses: http://localhost:8080")
    print("🛡️ Sekarang website ini sudah kebal terhadap suntikan script!")
    print("🔌 Tekan CTRL + C untuk mematikan.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n🔌 Server dinonaktifkan.")

if __name__ == "__main__":
    jalankan_server()

