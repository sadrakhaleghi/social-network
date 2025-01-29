class Graph:
    def __init__(self):
        self.adjacency_list = {}

    #add node
    def add_user(self, username):
        if username not in self.adjacency_list:
            self.adjacency_list[username] = []
        else:
            print(f"{username} already exists!")

    #add directional connection to another node
    def follow(self, follower, following):
        if follower in self.adjacency_list and following in self.adjacency_list:
            if following not in self.adjacency_list[follower]:
                self.adjacency_list[follower].append(following)
            else:
                print(f"{follower} is already following {following}.")
        else:
            print("Invalid user(s)")

    #destroy directional connection to another node
    def unfollow(self, follower, following):
        if follower in self.adjacency_list and following in self.adjacency_list[follower]:
            self.adjacency_list[follower].remove(following)

    #delete a node
    def deleteAccount(self, username):
        if username in self.adjacency_list:
            for user in self.adjacency_list:
                if username in self.adjacency_list[user]:
                    self.adjacency_list[user].remove(username)
            del self.adjacency_list[username]

    #get connected nodes
    def get_followings(self, username):
        return self.adjacency_list.get(username, [])

    def display_graph(self):
        for user, followings in self.adjacency_list.items():
            print(f"{user} -> {', '.join(followings) if followings else 'No followings'}")