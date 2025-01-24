import os


class SocialNetwork:
    def __init__(self):
        self.users = {}  # username : [password, [posts]]

    def load_users(self):
        users = {}
        if os.path.exists("information.txt"):
            with open("information.txt", "r") as file:
                for line in file:
                    username, password, posts = line.strip().split("|")
                    users[username] = {
                        "password": password,
                        "posts": posts.split(",") if posts else []
                    }
        return users

    def save_users(self):
        try:
            with open("information.txt", "w") as file:
                for username, data in self.users.items():
                    posts = ",".join(data["posts"])
                    password = data["password"]
                    line = username + "|" + password + "|" + posts + "\n"
                    file.write(line)
            print("Users saved successfully!")
        except Exception as e:
            print(f"Error saving users: {e}")

    def register_user(self):

        username = input("Enter a username: ")

        if username in self.users:
            print("Username already exists!")
            return

        password = input("Enter a password: ")

        self.users[username] = {"password": password, "posts": []}
        self.save_users()
        print("Registration successful!")

    def login_user(self):
        username = input("Enter your username: ")
        if username not in self.users:
            print("User not found!")
            return None
        password = input("Enter your password: ")

        if self.users[username]["password"] == password:
            print("Login successful!")
            return username
        else:
            print("Invalid username or password!")
            return None

    def show_profile(self, username):
        if username in self.users:
            print(f"Username: {username}")
            print("Posts:")
            for post in self.users[username]["posts"]:
                print(f"- {post}")
        else:
            print("User not found!")

    def create_post(self, username):
        if username in self.users:
            post = input("Enter your post: ")
            self.users[username]["posts"].append(post)
            self.save_users()
            print("Post created successfully!")
        else:
            print("User not found!")

    def edit_profile(self, username):
        if username in self.users:
            new_password = input("Enter new password: ")
            self.users[username]["password"] = new_password
            self.save_users()
            print("Profile updated successfully!")
        else:
            print("User not found!")

    def delete_account(self, username):
        if username in self.users:
            del self.users[username]
            self.save_users()
            print("Account deleted successfully!")
        else:
            print("User not found!")

    def main_menu(self):
        while True:
            print("\n1. Register\n2. Login\n3. Exit")
            choice = input("Choose an option: ")

            if choice == "1":
                self.register_user()
            elif choice == "2":
                username = self.login_user()
                if username:
                    while True:
                        print(
                            "\n1. Show Profile\n2. Create Post\n3. Edit Profile\n4. Delete Account\n5. Logout")
                        user_choice = input("Choose an option: ")
                        if user_choice == "1":
                            self.show_profile(username)
                        elif user_choice == "2":
                            self.create_post(username)
                        elif user_choice == "3":
                            self.edit_profile(username)
                        elif user_choice == "4":
                            self.delete_account(username)
                            break
                        elif user_choice == "5":
                            break
                        else:
                            print("Invalid choice!")
            elif choice == "3":
                break
            else:
                print("Invalid choice!")


if __name__ == "__main__":
    social_network = SocialNetwork()
    social_network.main_menu()
