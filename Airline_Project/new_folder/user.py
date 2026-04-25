class UserManager:
    def __init__(self):
        self.users = []
        self.logged_user = None

    def create_user(self, user_id, name, email, password, telephone, nationality):
        for user in self.users:
            if user["email"] == email or user["id"] == user_id:
                return {"success": False, "message": "This email or ID already exists."}

        new_user = {
            "id": user_id,
            "name": name,
            "email": email,
            "password": password,
            "telephone": telephone,
            "nationality": nationality,
            "bookings": [] 
        }
        self.users.append(new_user)
        return {"success": True, "message": "User account created successfully.", "user": new_user}

    def login(self, email, password):
        for user in self.users:
            if user["email"] == email and user["password"] == password:
                self.logged_user = user
                return {"success": True, "message": f"Welcome {user['name']}!", "user": user}
        return {"success": False, "message": "Invalid email or password."}

    def logout(self):
        if self.logged_user is None:
            return {"success": False, "message": "No user is logged in."}
        self.logged_user = None
        return {"success": True, "message": "Logged out successfully."}

    def view_profile(self):
        if self.logged_user is None:
            return {"success": False, "message": "No user is logged in."}
 
        profile = {
            "ID": self.logged_user["id"],
            "Name": self.logged_user["name"],
            "Email": self.logged_user["email"],
            "Telephone": self.logged_user["telephone"],
            "Nationality": self.logged_user["nationality"],
            "Bookings Count": len(self.logged_user["bookings"])
        }
        return {"success": True, "profile": profile}
    def view_bookings(self):
        if self.logged_user is None:
            return {"success": False, "message": "Log in first to view bookings."}

        if not self.logged_user["bookings"]:
            return {"success": True, "message": "No bookings found.", "bookings": []}

        return {"success": True, "bookings": self.logged_user["bookings"]}