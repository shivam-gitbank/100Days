class user:
    def __init__(self, username, id):
        self.username = username
        self.id = id
        self.followers = 0
        self.following = 0

    def follow(self, user):
        user.followers += 1
        self.following += 1

user1 = user("Aj", "001")
user2 = user("Bj", "002")

user1.follow(user2)
print(user1.followers, user1.following)