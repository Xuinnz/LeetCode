from collections import defaultdict

class Twitter:
    def __init__(self):
        # i need to list everything here, including users, their followings and followers
        # a hashmap for a user (key) check their followings (value, set)
        self.users = defaultdict(set)
        self.tweets = defaultdict(list) # recent 10 tweets of users
        self.timestamp = 0
        
            
    def postTweet(self, userId: int, tweetId: int) -> None:
        # userId is the one who tweeted, tweetId is not automatically generated
        count = len(self.tweets[userId])
        if count >= 10:
            curr_tweets = self.tweets[userId]
            self.tweets[userId] = curr_tweets[1:count]
        self.tweets[userId].append((self.timestamp, tweetId))
        self.timestamp += 1

    def getNewsFeed(self, userId: int) -> list[int]:
        # this retrieves 10 most recent tweed ID, that means we need time here
        # also includes the tweets of the user itself
        recent = []
        # get the most recent tweet of everyone
        for uid in self.users[userId] | {userId}:
            if self.tweets[uid]:
                idx = len(self.tweets[uid]) - 1
                ts, tweetId = self.tweets[uid][idx]
                recent.append((ts, tweetId, uid, idx))
        feed = []
        while recent and len(feed) < 10:
            best = max(recent) # get the most recent
            recent.remove(best)

            ts, tweetId, uid, idx = best
            feed.append(tweetId)

            if idx - 1 >= 0:
                next_ts, next_tweetId = self.tweets[uid][idx - 1]
                recent.append((next_ts, next_tweetId, uid, idx - 1))
        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.users[followerId].add(followeeId)


    def unfollow(self, followerId: int, followeeId: int) -> None:
        # unfollow
        if followerId != followeeId:
            self.users[followerId].discard(followeeId)


# Your Twitter object will be instantiated and called as such:
# obj = Twitter()
# obj.postTweet(userId,tweetId)
# param_2 = obj.getNewsFeed(userId)
# obj.follow(followerId,followeeId)
# obj.unfollow(followerId,followeeId)
