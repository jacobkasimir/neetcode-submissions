from collections import defaultdict, deque
import heapq
from typing import List

class Twitter:

    def __init__(self):
        self.time = 0
        # Stores a deque of (timestamp, tweetId) tuples, capped at 10 per user
        self.tweets = defaultdict(lambda: deque(maxlen=10))
        # Maps followerId -> set of followeeIds
        self.following = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        # maxlen=10 automatically evicts the oldest tweet when full
        self.tweets[userId].append((self.time, tweetId))

    def getNewsFeed(self, userId: int) -> List[int]:
        # Gather the user and everyone they follow
        users = self.following[userId] | {userId}
        
        # Pull up to 10 most recent tweets across all followed users
        # heapq.nlargest sorts by the first element of the tuple (self.time)
        candidates = []
        for uid in users:
            candidates.extend(self.tweets[uid])
            
        top_10 = heapq.nlargest(10, candidates)
        return [tweet_id for _, tweet_id in top_10]

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        # discard() safely does nothing if followeeId isn't in the set
        self.following[followerId].discard(followeeId)