from tkinter import Label , Button, LEFT ,Frame

def show_followings(window, username, graph):
    window.clear_frame()
    Label(window.root, text=f"{username}'s Followings", font=("Arial", 14)).pack(pady=10)

    followings = graph.get_followings(username)
    if followings:
        for user in followings:
            frame = Frame(window.root)
            frame.pack(pady=5)

            Label(frame, text=f"- {user}", font=("Arial", 12)).pack(side=LEFT, padx=5)
            Button(frame, text="Unfollow", command=lambda u=user: window.unfollow(username, u), width=10).pack(side=LEFT, padx=5)
            Button(frame, text="View Posts", command=lambda u=user: window.show_user_posts(username, u), width=10).pack(side=LEFT, padx=5) 

    else:
        Label(window.root, text="You're not following anyone!").pack(pady=10)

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