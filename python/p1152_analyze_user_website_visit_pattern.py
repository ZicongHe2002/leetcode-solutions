from collections import defaultdict
from itertools import combinations


class Solution:
    def mostVisitedPattern(self, username, timestamp, website):
        visits = defaultdict(list)
        for time, user, site in sorted(zip(timestamp, username, website)):
            visits[user].append((time, site))
        scores = defaultdict(int)
        for user_visits in visits.values():
            patterns = {
                (first[1], second[1], third[1])
                for first, second, third in combinations(user_visits, 3)
                if first[0] < second[0] < third[0]
            }
            for pattern in patterns:
                scores[pattern] += 1
        if not scores:
            return []
        return list(min(scores, key=lambda pattern: (-scores[pattern], pattern)))
