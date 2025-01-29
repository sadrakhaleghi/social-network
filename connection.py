from tkinter import Label , Button

def show_followings(window, username, graph):
    window.clear_frame()
    Label(window.root, text=f"{username}'s Followings", font=("Arial", 14)).pack(pady=10)

    followings = graph.get_followings(username)
    if followings:
        for user in followings:
            Label(window.root, text=f"- {user}").pack()
            Button(window.root , text="Unfollow" , command=lambda: window.unfollow(username , user), width=20).pack()
    else:
        Label(window.root, text="You're' not following anyone!").pack(pady=10)

    Button(window.root, text="Back", command=lambda: window.show_profile(username), width=20).pack(pady=10)


def show_followers(window, username,graph):
    window.clear_frame()
    Label(window.root, text=f"{username}'s Followers", font=("Arial", 14)).pack(pady=10)

    followers = [user for user, followings in graph.adjacency_list.items() if username in followings]
    if followers:
        for user in followers:
            Label(window.root, text=f"- {user}").pack()
    else:
        Label(window.root, text="No one is following you!").pack(pady=10)

    Button(window.root, text="Back", command=lambda: window.show_profile(username), width=20).pack(pady=10)