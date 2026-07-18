class Recommender:
    def __init__(self):
        self.users = {}
        self.items = set()

    def add_rating(self, user, item, rating):
        if user not in self.users:
            self.users[user] = {}
        self.users[user][item] = rating
        self.items.add(item)

    def load_data(self, data):
        for user, item, rating in data:
            self.add_rating(user, item, rating)

    def cosine_similarity(self, u1, u2):
        r1 = self.users.get(u1, {})
        r2 = self.users.get(u2, {})
        common = []
        for item in r1:
            if item in r2:
                common.append(item)
        if not common:
            return 0.0
        dot = 0
        for item in common:
            dot += r1[item] * r2[item]
        mag1 = 0
        for v in r1.values():
            mag1 += v * v
        mag2 = 0
        for v in r2.values():
            mag2 += v * v
        denom = (mag1 ** 0.5) * (mag2 ** 0.5)
        if denom == 0:
            return 0.0
        return dot / denom

    def predict_rating(self, user, item):
        if user in self.users and item in self.users[user]:
            return self.users[user][item]
        total_sim = 0.0
        weighted_sum = 0.0
        for other in self.users:
            if other == user:
                continue
            sim = self.cosine_similarity(user, other)
            if sim <= 0:
                continue
            if item in self.users[other]:
                weighted_sum += sim * self.users[other][item]
                total_sim += sim
        if total_sim == 0:
            return 0.0
        return weighted_sum / total_sim

    def recommend(self, user, n=5):
        if user not in self.users:
            return []
        candidates = []
        for item in self.items:
            if item not in self.users[user]:
                candidates.append(item)
        scored = []
        for item in candidates:
            score = self.predict_rating(user, item)
            scored.append((score, item))
        scored.sort(reverse=True)
        result = []
        for score, item in scored[:n]:
            result.append((item, round(score, 2)))
        return result


SAMPLE_DATA = [
    ("Aarav", "3 Idiots", 5),
    ("Aarav", "Dangal", 4),
    ("Aarav", "Bahubali", 5),
    ("Aarav", "Sholay", 3),
    ("Priya", "Dangal", 5),
    ("Priya", "PK", 4),
    ("Priya", "DDLJ", 5),
    ("Priya", "Chak De India", 4),
    ("Priya", "ZNMD", 3),
    ("Vikram", "3 Idiots", 4),
    ("Vikram", "Bahubali", 3),
    ("Vikram", "Sholay", 5),
    ("Vikram", "Lagaan", 4),
    ("Vikram", "PK", 2),
    ("Ananya", "DDLJ", 5),
    ("Ananya", "ZNMD", 4),
    ("Ananya", "3 Idiots", 3),
    ("Ananya", "Chak De India", 5),
    ("Ananya", "Dangal", 2),
    ("Rohan", "Lagaan", 5),
    ("Rohan", "Sholay", 4),
    ("Rohan", "3 Idiots", 4),
    ("Rohan", "Bahubali", 3),
    ("Rohan", "PK", 5),
    ("Neha", "PK", 4),
    ("Neha", "Dangal", 4),
    ("Neha", "3 Idiots", 5),
    ("Neha", "ZNMD", 3),
    ("Neha", "Chak De India", 3),
]
