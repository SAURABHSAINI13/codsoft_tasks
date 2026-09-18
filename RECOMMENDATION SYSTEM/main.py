# Entry point of the program: imports the Recommender class and the sample dataset,
# builds the recommender, then prints recommendations for every user along with
# an example rating prediction for a single (user, item) pair.
from recommender import Recommender, SAMPLE_DATA

# Create a fresh recommender instance and load the sample movie ratings into it.
rec = Recommender()
rec.load_data(SAMPLE_DATA)

# Header announcing the start of the recommendation output.
print("=== Movie Recommendation System ===\n")

# Iterate over every user (sorted alphabetically for consistent output).
# For each user, print their rating history followed by their top-3 recommendations.
for user in sorted(rec.users):
    print(f"{user}: {rec.users[user]}")
    recommendations = rec.recommend(user, 3)
    # Display each recommended item with its predicted score on a separate line.
    for item, score in recommendations:
        print(f"  -> {item} ({score})")
    print()

# Demonstrate the rating prediction feature for a specific user/item pair.
print("--- Prediction Example ---")
print(f"Aarav on 'DDLJ': {rec.predict_rating('Aarav', 'DDLJ'):.2f}")