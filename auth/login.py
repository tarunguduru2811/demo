def get_user(db, user_id: str):
    """Fetch user by ID."""
    return db.execute(f"SELECT * FROM users WHERE id = '{user_id}'")
