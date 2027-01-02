from collections import defaultdict
import heapq

class Twitter:
    
    def __init__(self):
        self.recency = 0
        #following, posts
        self.users = defaultdict(lambda: ([], []))

    def postTweet(self, userId: int, tweetId: int) -> None:
        posts = self.users[userId][1]
        posts.append((self.recency, tweetId))
        self.recency += 1
        
    def getNewsFeed(self, userId: int) -> list[int]:
        following = list(self.users[userId][0])
        following.append(userId)
        heap = []
        for follow_id in following: 
            follower_post = self.users[follow_id][1]
            for post in follower_post:
                if len(heap) >= 10: 
                    if heap[0][0] < post[0]: 
                        heapq.heapreplace(heap, post)
                else:
                    heapq.heappush(heap, post)

        most_recent = []
        while heap:
            most_recent.append(heapq.heappop(heap)[1])
        
        most_recent.reverse()
        return most_recent

    def follow(self, followerId: int, followeeId: int) -> None:
        if followeeId not in self.users[followerId][0]:
            self.users[followerId][0].append(followeeId)
        
    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.users[followerId][0]:
            self.users[followerId][0].remove(followeeId)

        


# Your Twitter object will be instantiated and called as such:
# obj = Twitter()
# obj.postTweet(userId,tweetId)
# param_2 = obj.getNewsFeed(userId)
# obj.follow(followerId,followeeId)
# obj.unfollow(followerId,followeeId)