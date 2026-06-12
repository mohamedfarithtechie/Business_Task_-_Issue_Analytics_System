from app import create_app
from app.extensions import db

app = create_app()


@app.cli.command("db-init")
def db_init():
    """Create all database tables."""
    with app.app_context():
        db.create_all()
        print("✅ All tables created.")


if __name__ == "__main__":
    app.run(debug=True)
