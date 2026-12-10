import heapq
class Twitter:

    def __init__(self):
        self.fl = defaultdict(set)
        self.twts = defaultdict(list)
        self.time = 0


    def postTweet(self, userId: int, tweetId: int) -> None:
        self.twts[userId].append((self.time, tweetId))
        self.time += 1
        

    def getNewsFeed(self, userId: int) -> list[int]:
        hp = []
        ans = []
        users = self.fl[userId] | {userId}

        for userid in users:
            if userid in self.twts:
                idx = len(self.twts[userid]) - 1
                stamp, twtid = self.twts[userid][idx]
                heapq.heappush_max(hp, (stamp, twtid, userid, idx))

        while hp and len(ans) < 10:
            stamp, twtid, userid, idx = heapq.heappop_max(hp)
            ans.append(twtid)
            if idx-1 >= 0:
                stamp, twtid = self.twts[userid][idx-1]
                heapq.heappush_max(hp, (stamp, twtid, userid, idx - 1))
        return ans
            
    def follow(self, followerId: int, followeeId: int) -> None:
        self.fl[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.fl[followerId]:
            self.fl[followerId].remove(followeeId)


# Your Twitter object will be instantiated and called as such:
# obj = Twitter()
# obj.postTweet(userId,tweetId)
# param_2 = obj.getNewsFeed(userId)
# obj.follow(followerId,followeeId)
# obj.unfollow(followerId,followeeId)