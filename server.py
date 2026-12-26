#!/usr/bin/env python3
"""
ポトリス2 ローカルサーバー
使い方: python server.py
ブラウザで http://localhost:8080 を開く
"""
import http.server
import socketserver
import os

PORT = 8080
DIR  = os.path.dirname(os.path.abspath(__file__))

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIR, **kwargs)
    def log_message(self, fmt, *args):
        print(f"[{self.address_string()}] {fmt % args}")

print(f"サーバー起動中: http://localhost:{PORT}")
print("終了するには Ctrl+C を押してください")

with socketserver.TCPServer(("127.0.0.1", PORT), Handler) as httpd:
    httpd.serve_forever()
