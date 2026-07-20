"""NA Test: FastAPI root-level app.

NicheApps compatibility test app for the ``python`` Dockerfile template:
- requirements.txt + main.py at repo root
- FastAPI + uvicorn (start command inferred as ``uvicorn main:app``)
- /health endpoint, all settings have defaults
"""

import os
from datetime import datetime, timezone

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(title="NA Test FastAPI")

_PAGE = """<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="UTF-8" />
  <title>NA Test: FastAPI</title>
  <style>
    body { font-family: sans-serif; background: #0f2027; color: #eee;
           display: grid; place-items: center; min-height: 100vh; margin: 0; }
    .card { background: #203a43; padding: 3rem; border-radius: 12px;
            max-width: 560px; }
    h1 { color: #6dd5ed; }
    code { background: #2c5364; padding: 0.1em 0.4em; border-radius: 4px; }
  </style>
</head>
<body>
  <div class="card">
    <h1>NicheApps FastAPI テスト</h1>
    <p>requirements.txt + main.py だけのルート直下 Python アプリです。</p>
    <p><code>python</code> テンプレートで <code>uvicorn main:app</code> が
       推論されれば、このページが表示されます。</p>
    <p id="api">API 確認中...</p>
  </div>
  <script>
    fetch("/api/info").then(r => r.json()).then(d => {
      document.getElementById("api").textContent =
        "API OK: server time = " + d.server_time;
    }).catch(e => {
      document.getElementById("api").textContent = "API error: " + e;
    });
  </script>
</body>
</html>"""


@app.get("/", response_class=HTMLResponse)
async def root() -> str:
    return _PAGE


@app.get("/health")
async def health() -> dict:
    return {"status": "ok"}


@app.get("/api/info")
async def info() -> dict:
    return {
        "app": "na-test-fastapi",
        "server_time": datetime.now(timezone.utc).isoformat(),
        "port": os.environ.get("PORT", "8080"),
    }
