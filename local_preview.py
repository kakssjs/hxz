# -*- coding: utf-8 -*-
"""本地网页预览服务器：把 web 构建产物目录以 HTTP 形式提供给浏览器。
用法：python local_preview.py [端口]（默认目录为 ./site，可用第二个参数指定其他目录）
"""
import functools
import http.server
import os
import socket
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
WEB_DIR = os.path.join(ROOT, "site")


def find_free_port(start):
    for port in range(start, start + 50):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            try:
                s.bind(("127.0.0.1", port))
                return port
            except OSError:
                continue
    raise SystemExit("no free port")


def main():
    if not os.path.isdir(WEB_DIR):
        raise SystemExit(
            "未找到 夜宴谜局/web/ 。请先用 Ren'Py launcher 执行一次「网页构建」生成该目录，"
            "或运行: renpy.exe 夜宴谜局 launcher web_build（需 SDK 支持）。"
        )
    port = find_free_port(int(sys.argv[1]) if len(sys.argv) > 1 else 8040)
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=WEB_DIR)
    httpd = http.server.ThreadingHTTPServer(("127.0.0.1", port), handler)
    url = f"http://127.0.0.1:{port}/index.html"
    print("Local preview:", url)
    print("Serving:", WEB_DIR)
    print("Ctrl+C to stop.")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
