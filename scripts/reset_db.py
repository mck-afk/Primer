def reset_db():
    import sys
    import os
    sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
    from app import db, create_app
    app = create_app()
    with app.app_context():
        db.drop_all()
        db.create_all()

if __name__ == "__main__":
    reset_db()
    print("Database reset and new schema created.")
