from auth_service import register_user

def test_register_user():
    user = register_user("alice@example.com", "SecurePass123!")
    assert user["email"] == "alice@example.com"
    assert user["status"] == "pending_verification"
    assert ":" in user["password_hash"]
