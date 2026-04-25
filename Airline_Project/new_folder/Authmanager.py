class Auth_Manager:
    def __init__(self):
        self.users = []
        self.staff_users = []
        self.logged_user = None

    # User Sign Up
    def signup_user(self, name, user_id, email, password):
        for user in self.users:
            if user["email"] == email or user["id"] == user_id:
                return {"success": False, "message": "This email or ID already exists."}

        new_user = {"name": name, "email": email, "id": user_id, "password": password}
        self.users.append(new_user)
        return {"success": True, "message": "User account created successfully.", "user": new_user}



    # User Login
    def login_user(self, email, password):
        for user in self.users:
            if user["email"] == email and user["password"] == password:
                self.logged_user = user
                return {"success": True, "message": f"Welcome {user['name']}!", "user": user}
        return {"success": False, "message": "Invalid email or password."}

    # Staff Login
    def login_staff(self, email, password):
        for user in self.staff_users:
            if user["email"] == email and user["password"] == password:
                self.logged_user = user
                return {"success": True, "message": f"Welcome {user['name']}!", "user": user}
        return {"success": False, "message": "Invalid email or password."}