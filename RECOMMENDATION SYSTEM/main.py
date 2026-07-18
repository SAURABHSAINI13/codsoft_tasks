from recommender import Recommender, SAMPLE_DATA

rec = Recommender()
rec.load_data(SAMPLE_DATA)

print("=== Movie Recommendation System ===\n")

for user in sorted(rec.users):
    print(f"{user}: {rec.users[user]}")
    recommendations = rec.recommend(user, 3)
    for item, score in recommendations:
        print(f"  -> {item} ({score})")
    print()

print("--- Prediction Example ---")
print(f"Aarav on 'DDLJ': {rec.predict_rating('Aarav', 'DDLJ'):.2f}")