import os
from erp import create_app, db

app = create_app()

def init_runtime_database():
    with app.app_context():
        db.create_all()

try:
    init_runtime_database()
except Exception as exc:
    print(f"[startup] database initialization warning: {exc}")

if __name__ == "__main__":
    port = int(os.getenv("PORT", "5000"))
    app.run(host="0.0.0.0", port=port, debug=os.getenv("FLASK_ENV") != "production")
