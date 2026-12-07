"""Minimal standard-library HTTP API for the job feed.

Run from this directory: python app.py
GET /jobs?city=Pune&q=analyst
"""
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse
from pathlib import Path
import json

from jobfeed.feed import load, search

ROOT = Path(__file__).resolve().parent
JOBS = load(ROOT / "data" / "jobs.json")


class JobHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path != "/jobs":
            self.send_error(404, "Not found")
            return
        params = parse_qs(parsed.query)
        jobs = search(
            JOBS,
            city=params.get("city", [None])[0],
            role_contains=params.get("q", [None])[0],
            fresher_only=params.get("fresher_only", ["true"])[0].lower()
            not in ("0", "false", "no"),
        )
        payload = json.dumps(jobs, ensure_ascii=False).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(payload)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(payload)

    def log_message(self, format, *args):
        pass


if __name__ == "__main__":
    print("Serving job API at http://127.0.0.1:8000/jobs")
    HTTPServer(("0.0.0.0", 8000), JobHandler).serve_forever()
