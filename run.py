"""Local start and compatibility with Render services using python run.py."""
import os
import sys

from app import app


if __name__ == "__main__":
    if os.getenv("RENDER") == "true":
        port = int(os.getenv("PORT", "10000"))
        os.execl(sys.executable, sys.executable, "-m", "gunicorn",
                 "--bind", f"0.0.0.0:{port}", "app:app")
    else:
        app.run(host="127.0.0.1", port=5000, debug=False)
