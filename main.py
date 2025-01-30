import graph_class
import connection

import os
from tkinter import *
from tkinter import messagebox

class SocialNetworkGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Social Network")
        self.users = self.load_users()

        self.root.geometry("500x400")
        self.show_main_menu()

        self.usersGraph = graph_class.Graph()
        self.loadToGraph()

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
                    file.write(f"{username}|{data['password']}|{posts}\n")
            print("Users saved successfully!")
        except Exception as e:
            print(f"Error saving users: {e}")

    def loadToGraph(self):
        if os.path.exists("connection.txt"):
            with open("connection.txt", "r") as file:
                for line in file:
                    username, followings = line.strip().split("|")
                    self.usersGraph.adjacency_list[username] = followings.split(",") if followings else []

    def save_users_by_connection(self):
        try:
            with open("connection.txt", "w") as file:
                for username, followings in self.usersGraph.adjacency_list.items():  # FIX: Use adjacency_list
                    followings_str = ",".join(followings)  
                    file.write(f"{username}|{followings_str}\n")  
            print("Connections saved successfully!")
        except Exception as e:
            print(f"Error saving connections: {e}")



    def clear_frame(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def show_main_menu(self):
        self.clear_frame()
        Label(self.root, text="Social Network", font=("Arial", 16)).pack(pady=20)
        Button(self.root, text="Register", command=self.show_register, width=20).pack(pady=10)
        Button(self.root, text="Login", command=self.show_login, width=20).pack(pady=10)
        Button(self.root, text="Project Credits", command=self.show_credits, width=20).pack(pady=10)
        Button(self.root, text="Contact Support", command=self.show_contact_support, width=20).pack(pady=10)
        Button(self.root, text="Exit", command=self.root.quit, width=20).pack(pady=10)

    def show_register(self):
        self.clear_frame()
        Label(self.root, text="Register", font=("Arial", 14)).pack(pady=10)

        self.register_username = Entry(self.root, width=30)
        self.register_username.pack(pady=10)
        Label(self.root, text="Username").pack()

        self.register_password = Entry(self.root, width=30, show="*")
        self.register_password.pack(pady=10)
        Label(self.root, text="Password").pack()

        Button(self.root, text="Register", command=self.register_user, width=20).pack(pady=10)
        Button(self.root, text="Back", command=self.show_main_menu, width=20).pack(pady=10)

    def register_user(self):
        username = self.register_username.get()
        password = self.register_password.get()

        if username in self.users:
            messagebox.showerror("Error", "Username already exists!")
            return

        self.users[username] = {"password": password, "posts": []}
        self.save_users()
        self.usersGraph.add_user(username)
        self.save_users_by_connection()
        messagebox.showinfo("Success", "Registration successful!")
        self.show_main_menu()

    def show_login(self):
        self.clear_frame()
        Label(self.root, text="Login", font=("Arial", 14)).pack(pady=10)

        self.login_username = Entry(self.root, width=30)
        self.login_username.pack(pady=10)
        Label(self.root, text="Username").pack()

        self.login_password = Entry(self.root, width=30, show="*")
        self.login_password.pack(pady=10)
        Label(self.root, text="Password").pack()

        Button(self.root, text="Login", command=self.login_user, width=20).pack(pady=10)
        Button(self.root, text="Forgot Password?", command=self.show_forgot_password, width=20).pack(pady=10)
        Button(self.root, text="Back", command=self.show_main_menu, width=20).pack(pady=10)
    def show_forgot_password(self):
        self.clear_frame()
        Label(self.root, text="Forgot Password", font=("Arial", 14)).pack(pady=10)

        self.forgot_username = Entry(self.root, width=30)
        self.forgot_username.pack(pady=10)
        Label(self.root, text="Enter Username").pack()

        self.new_password = Entry(self.root, width=30, show="*")
        self.new_password.pack(pady=10)
        Label(self.root, text="New Password").pack()

        Button(self.root, text="Reset Password", command=self.reset_password, width=20).pack(pady=10)
        Button(self.root, text="Back", command=self.show_login, width=20).pack(pady=10)
    def reset_password(self):
        username = self.forgot_username.get()
        new_password = self.new_password.get()

        if username not in self.users:
            messagebox.showerror("Error", "User not found!")
            return

        if not new_password:
            messagebox.showerror("Error", "Password cannot be empty!")
            return

        self.users[username]["password"] = new_password
        self.save_users()
        messagebox.showinfo("Success", "Password reset successfully!")
        self.show_login()
    def login_user(self):
        username = self.login_username.get()
        password = self.login_password.get()

        if username not in self.users:
            messagebox.showerror("Error", "User not found!")
            return

        if self.users[username]["password"] == password:
            messagebox.showinfo("Success", "Login successful!")
            self.show_user_menu(username)
        else:
            messagebox.showerror("Error", "Invalid username or password!")

    def show_user_menu(self, username):
        self.clear_frame()
        Label(self.root, text=f"Welcome, {username}!", font=("Arial", 14)).pack(pady=10)
        Button(self.root, text="Show Profile", command=lambda: self.show_profile(username), width=20).pack(pady=10)
        Button(self.root, text="Create Post", command=lambda: self.create_post(username), width=20).pack(pady=10)
        Button(self.root, text="Edit Profile", command=lambda: self.edit_profile(username), width=20).pack(pady=10)
        Button(self.root, text="Delete Account", command=lambda: self.delete_account(username), width=20).pack(pady=10)
        Button(self.root, text="Logout", command=self.show_main_menu, width=20).pack(pady=10)

    def show_profile(self, username):
        self.clear_frame()
        Label(self.root, text=f"Profile: {username}", font=("Arial", 14)).pack(pady=10)

        following_frame = Frame(self.root)
        following_frame.pack(pady=10)

        #Show followings and followers
        Button(following_frame , text="Show Followings" , command=lambda: connection.show_followings(self , username, self.usersGraph) , width=20).pack(side=LEFT , padx=5)
        Button(following_frame , text="Show Followers" , command=lambda: connection.show_followers(self, username, self.usersGraph) , width=20).pack(side=LEFT , padx=5)
        Button(following_frame, text="Recommended", command=lambda: self.show_recommended_users(username), width=20).pack(side=LEFT, padx=5)
        Button(following_frame, text="Show All Users", command=lambda: self.show_all_users(username), width=20).pack(side=LEFT, padx=5)

        if username in self.users:
            Label(self.root, text="Posts:").pack()
            for index, post in enumerate(self.users[username]["posts"]):
                post_frame = Frame(self.root)
                post_frame.pack(pady=5)
                Label(post_frame, text=f"{index + 1}. {post}").pack(side=LEFT)
                Button(post_frame, text="Edit", command=lambda idx=index: self.edit_post(username, idx)).pack(side=LEFT, padx=5)
                Button(post_frame, text="Delete", command=lambda idx=index: self.delete_post(username, idx)).pack(side=LEFT, padx=5)
        else:
            Label(self.root, text="User not found!").pack()

        Button(self.root, text="Back", command=lambda: self.show_user_menu(username), width=20).pack(pady=10)

    def show_all_users(self, username):
        self.clear_frame()
        Label(self.root, text="All Users", font=("Arial", 14)).pack(pady=10)

        for user in self.usersGraph.adjacency_list.keys():
            if user == username:
                continue 

            frame = Frame(self.root)
            frame.pack(pady=5)

            Label(frame, text=user, font=("Arial", 12)).pack(side=LEFT, padx=5)

            if user not in self.usersGraph.adjacency_list[username]:
                Button(frame, text="Follow", command=lambda u=user: self.follow_user(username, u), width=10).pack(side=LEFT, padx=5)

        Button(self.root, text="Back", command=lambda: self.show_profile(username), width=20).pack(pady=10)


    def show_recommended_users(self, username):
        self.clear_frame()
        Label(self.root, text="Recommended Users", font=("Arial", 14)).pack(pady=10)

        recommended = self.calculate_similarity(username) 

        if not recommended: 
            recommended = self.get_new_users(username)

        for user in recommended:
            frame = Frame(self.root)
            frame.pack(pady=5)
            Label(frame, text=user, font=("Arial", 12)).pack(side=LEFT, padx=5)
            Button(frame, text="Follow", command=lambda u=user: self.follow_user(username, u)).pack(side=LEFT, padx=5)

        Button(self.root, text="Back", command=lambda: self.show_profile(username), width=20).pack(pady=10)


    def calculate_similarity(self, username):
        user_followers = {u for u in self.usersGraph.adjacency_list if username in self.usersGraph.adjacency_list[u]}
        scores = {}

        for other_user in self.usersGraph.adjacency_list:
            if other_user == username or other_user in self.usersGraph.adjacency_list[username]:
                continue  

            other_followers = {u for u in self.usersGraph.adjacency_list if other_user in self.usersGraph.adjacency_list[u]}
            common_followers = user_followers & other_followers
            t_unique_followers = user_followers | other_followers
            unique_followers =list(set(t_unique_followers) - set(common_followers))
            if unique_followers:  
                score = len(common_followers) / len(unique_followers)
                scores[other_user] = score
            elif not unique_followers and common_followers:
                scores[other_user] = 1

        recommended_users = sorted(scores, key=scores.get, reverse=True)[:6]
            
        if len(recommended_users) < 6:
            new_users = self.get_new_users(username)
            for user in new_users:
                if user not in recommended_users and len(recommended_users) < 6:
                    recommended_users.append(user)

        return recommended_users

    

    def get_new_users(self, username):
        all_users = list(self.usersGraph.adjacency_list.keys())[::-1]  
        new_users = [u for u in all_users if u != username and u not in self.usersGraph.adjacency_list[username]]
        return new_users[:6] 

    def follow_user(self, follower, following):
        if following not in self.usersGraph.adjacency_list[follower]:
            self.usersGraph.follow(follower, following) 
            self.save_users_by_connection()  
            messagebox.showinfo("Success", f"You are now following {following}!")
        else:
            messagebox.showerror("Error", "You are already following this user!")


    def unfollow(self, follower, following):
        if follower in self.usersGraph.adjacency_list and following in self.usersGraph.adjacency_list[follower]:
            self.usersGraph.unfollow(follower , following)
            self.save_users_by_connection()
            messagebox.showinfo("Success", f"You unfollowed {following}!")
        else:
            messagebox.showerror("Error")


    def show_user_posts(self, viewer, target_user):
        self.clear_frame()
        Label(self.root, text=f"{target_user}'s Posts", font=("Arial", 14)).pack(pady=10)

        if target_user in self.users and self.users[target_user]["posts"]:
            for post in self.users[target_user]["posts"]:
                Label(self.root, text=f"- {post}").pack()
        else:
            Label(self.root, text="No posts available!").pack(pady=10)

        Button(self.root, text="Back", command=lambda: connection.show_followings(self, viewer, self.usersGraph), width=20).pack(pady=10)



    def create_post(self, username):
        self.clear_frame()
        Label(self.root, text="Create Post", font=("Arial", 14)).pack(pady=10)

        self.post_content = Entry(self.root, width=30)
        self.post_content.pack(pady=10)
        Label(self.root, text="Post Content").pack()

        Button(self.root, text="Post", command=lambda: self.save_post(username), width=20).pack(pady=10)
        Button(self.root, text="Back", command=lambda: self.show_user_menu(username), width=20).pack(pady=10)

    def save_post(self, username):
        post = self.post_content.get()
        if username in self.users:
            self.users[username]["posts"].append(post)
            self.save_users()
            messagebox.showinfo("Success", "Post created successfully!")
            self.show_user_menu(username)
        else:
            messagebox.showerror("Error", "User not found!")

    def edit_post(self, username, post_index):
        self.clear_frame()
        Label(self.root, text="Edit Post", font=("Arial", 14)).pack(pady=10)

        self.edit_post_content = Entry(self.root, width=30)
        self.edit_post_content.insert(0, self.users[username]["posts"][post_index])
        self.edit_post_content.pack(pady=10)
        Label(self.root, text="New Post Content").pack()

        Button(self.root, text="Save", command=lambda: self.save_edited_post(username, post_index), width=20).pack(pady=10)
        Button(self.root, text="Back", command=lambda: self.show_profile(username), width=20).pack(pady=10)

    def save_edited_post(self, username, post_index):
        new_post = self.edit_post_content.get()
        if username in self.users:
            self.users[username]["posts"][post_index] = new_post
            self.save_users()
            messagebox.showinfo("Success", "Post updated successfully!")
            self.show_profile(username)
        else:
            messagebox.showerror("Error", "User not found!")

    def delete_post(self, username, post_index):
        if username in self.users:
            del self.users[username]["posts"][post_index]
            self.save_users()
            messagebox.showinfo("Success", "Post deleted successfully!")
            self.show_profile(username)
        else:
            messagebox.showerror("Error", "User not found!")

    def edit_profile(self, username):
        self.clear_frame()
        Label(self.root, text="Edit Profile", font=("Arial", 14)).pack(pady=10)

        Label(self.root, text="New Username").pack()
        self.new_username = Entry(self.root, width=30)
        self.new_username.pack(pady=10)

        Label(self.root, text="New Password").pack()
        self.new_password = Entry(self.root, width=30, show="*")
        self.new_password.pack(pady=10)

        Button(self.root, text="Save", command=lambda: self.save_profile(username), width=20).pack(pady=10)
        Button(self.root, text="Back", command=lambda: self.show_user_menu(username), width=20).pack(pady=10)

    def save_profile(self, old_username):
        new_username = self.new_username.get()
        new_password = self.new_password.get()

        if not new_username or not new_password:
            messagebox.showerror("Error", "Username and password cannot be empty!")
            return

        if new_username in self.users and new_username != old_username:
            messagebox.showerror("Error", "Username already exists!")
            return

        if new_username != old_username:
            self.users[new_username] = self.users.pop(old_username)
            self.usersGraph.adjacency_list[new_username] = self.usersGraph.adjacency_list.pop(old_username)
            for user in self.usersGraph.adjacency_list:
                if old_username in self.usersGraph.adjacency_list[user]:
                    self.usersGraph.adjacency_list[user].remove(old_username)
                    self.usersGraph.adjacency_list[user].append(new_username)

        self.users[new_username]["password"] = new_password
        self.save_users()
        self.save_users_by_connection()
        messagebox.showinfo("Success", "Profile updated successfully!")
        self.show_user_menu(new_username)
    def delete_account(self, username):
        if username in self.users:
            del self.users[username]
            self.usersGraph.deleteAccount(username)  
            self.save_users()
            self.save_users_by_connection() 
            messagebox.showinfo("Success", "Account deleted successfully!")
            self.show_main_menu()
        else:
            messagebox.showerror("Error", "User not found!")

    def show_contact_support(self):
        self.clear_frame()
        Label(self.root, text="Contact Support", font=("Arial", 14)).pack(pady=10)
        Label(self.root, text="For any inquiries, please contact us at:", font=("Arial", 12)).pack(pady=5)
        Label(self.root, text="Email: Khedria95@gmail.com", font=("Arial", 12), fg="blue").pack(pady=5)
        Button(self.root, text="Back", command=self.show_main_menu, width=20).pack(pady=10)
    def show_credits(self):
        self.clear_frame()
        Label(self.root, text="Project Credits", font=("Arial", 14)).pack(pady=10)
        Label(self.root, text="Team Members:", font=("Arial", 12)).pack(pady=5)
        Label(self.root, text="1. Amir Hossein Saleh").pack(pady=5)
        Label(self.root, text="2. Amir Mohammad Khedri").pack(pady=5)
        Label(self.root, text="3. Sadra Khaleghi").pack(pady=5)
        Button(self.root, text="Back", command=self.show_main_menu, width=20).pack(pady=10)
if __name__ == "__main__":
    root = Tk()
    app = SocialNetworkGUI(root)
    root.mainloop()