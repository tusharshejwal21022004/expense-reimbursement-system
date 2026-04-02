from models.user_model import User

# Dummy users for authentication
users = {
    "employee1": {"password": "emp123", "role": "employee"},
    "manager1": {"password": "mgr123", "role": "manager"},
    "finance1": {"password": "fin123", "role": "finance"}
}


def login(username, password):
    if username in users and users[username]["password"] == password:
        user = User(
            user_id=1,
            username=username,
            role=users[username]["role"]
        )
        return {
            "status": "success",
            "message": "Login successful",
            "user": user.to_dict()
        }

    return {
        "status": "failed",
        "message": "Invalid credentials"
    }