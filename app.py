import os

from flask import Flask

app = Flask(__name__)


@app.get("/")
def home():
    return """
    <!doctype html>
    <html lang="en">
    <head><meta charset="utf-8"><title>Dorca Cloud Python demo</title></head>
    <body style="font-family: system-ui; max-width: 40rem; margin: 4rem auto;">
      <h1>Hello from Python</h1>
      <p>Deployed with Dorca Cloud.</p>
    </body>
    </html>
    """


@app.get("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "5000")))
