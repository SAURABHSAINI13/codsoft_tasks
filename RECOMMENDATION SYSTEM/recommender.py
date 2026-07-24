# Recommender class implements a collaborative filtering recommendation system.
# It predicts user ratings for unseen items based on similarity between users
# and suggests the top-N items a user is most likely to enjoy.
class Recommender:
    # Constructor initialises the data structures used to store ratings.
    # 'users' maps each username to a dictionary of {item: rating}.
    # 'items' is a set that keeps track of every unique item seen so far.
    def __init__(self):
        self.users = {}
        self.items = set()

    # Adds a single (user, item, rating) entry into the system.
    # Creates a new user record if the user does not already exist,
    # stores the rating, and records the item in the global item set.
    def add_rating(self, user, item, rating):
        if user not in self.users:
            self.users[user] = {}
        self.users[user][item] = rating
        self.items.add(item)

    # Loads a list of (user, item, rating) tuples into the recommender
    # by repeatedly calling add_rating for each entry.
    def load_data(self, data):
        for user, item, rating in data:
            self.add_rating(user, item, rating)

    # Computes the cosine similarity between two users based on their ratings.
    # Cosine similarity measures the angle between two rating vectors:
    # a value of 1 means identical taste, 0 means no shared preference.
    # Returns 0.0 when users share no common items or when a magnitude is zero.
    def cosine_similarity(self, u1, u2):
        # Fetch the rating dictionaries for both users.
        r1 = self.users.get(u1, {})
        r2 = self.users.get(u2, {})
        # Collect the items that both users have rated (the intersection).
        common = []
        for item in r1:
            if item in r2:
                common.append(item)
        # If there is no overlap in ratings, similarity is undefined -> return 0.
        if not common:
            return 0.0
        # Dot product: sum of products of ratings for commonly rated items.
        dot = 0
        for item in common:
            dot += r1[item] * r2[item]
        # Magnitude (length) of the first user's rating vector.
        mag1 = 0
        for v in r1.values():
            mag1 += v * v
        # Magnitude (length) of the second user's rating vector.
        mag2 = 0
        for v in r2.values():
            mag2 += v * v
        # Cosine similarity = dot product / (product of magnitudes).
        denom = (mag1 ** 0.5) * (mag2 ** 0.5)
        # Guard against division by zero.
        if denom == 0:
            return 0.0
        return dot / denom

    # Predicts the rating a given user would give to an item they have not rated.
    # If the user has already rated the item, the existing rating is returned.
    # Otherwise, a weighted average of other users' ratings is computed,
    # where the weights are the cosine similarities between the target user
    # and each other user who has rated the item.
    def predict_rating(self, user, item):
        # Short-circuit: if the user already rated this item, just return it.
        if user in self.users and item in self.users[user]:
            return self.users[user][item]
        # Accumulators for the similarity-weighted sum of ratings and the total similarity weight.
        total_sim = 0.0
        weighted_sum = 0.0
        # Iterate over every other user in the system.
        for other in self.users:
            # Skip comparing the user with themselves.
            if other == user:
                continue
            # Measure how similar 'other' is to the target 'user'.
            sim = self.cosine_similarity(user, other)
            # Ignore users with zero or negative similarity (no useful signal).
            if sim <= 0:
                continue
            # Only contribute to the prediction if 'other' has rated the target item.
            if item in self.users[other]:
                weighted_sum += sim * self.users[other][item]
                total_sim += sim
        # If no similar user has rated the item, fall back to a neutral 0.0 prediction.
        if total_sim == 0:
            return 0.0
        # Weighted average = sum of (similarity * rating) / sum of similarities.
        return weighted_sum / total_sim

    # Generates the top-N item recommendations for a given user.
    # It considers every item the user has NOT yet rated, predicts a score
    # for each, sorts them by predicted score (descending), and returns the best N.
    def recommend(self, user, n=5):
        # An unknown user has no profile to base recommendations on.
        if user not in self.users:
            return []
        # Build the list of candidate items: items the user has not rated.
        candidates = []
        for item in self.items:
            if item not in self.users[user]:
                candidates.append(item)
        # Predict a score for every candidate item.
        scored = []
        for item in candidates:
            score = self.predict_rating(user, item)
            scored.append((score, item))
        # Sort by predicted score, highest first.
        scored.sort(reverse=True)
        # Keep only the top-N items and format them as (item, rounded score) tuples.
        result = []
        for score, item in scored[:n]:
            result.append((item, round(score, 2)))
        return result


# Sample dataset: each tuple is (user, movie, rating on a 1-5 scale).
# This data simulates a small group of users rating Bollywood movies,
# and is used to demonstrate the recommender in main.py.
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
