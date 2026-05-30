import pandas as pd
import random

reviews = {
    "Positive": [
        "Great product", "Excellent quality", "Worth every penny",
        "Amazing purchase", "Fantastic service", "Highly recommended",
        "Loved it", "Very useful", "Best product ever", "Good value for money"
    ],
    "Negative": [
        "Terrible service", "Waste of money", "Very bad quality",
        "Poor packaging", "Not worth it", "Disappointed",
        "Worst purchase", "Returned immediately", "Defective item", "Would not recommend"
    ],
    "Neutral": [
        "Average product", "Okay experience", "Nothing special",
        "Works as expected", "Decent quality", "Acceptable",
        "Neither good nor bad", "Standard item", "Average purchase", "Fine overall"
    ]
}

records = []
for i in range(1, 501):
    sentiment = random.choice(list(reviews.keys()))
    text = random.choice(reviews[sentiment])
    annots = [sentiment] * 3
    if random.random() < 0.2:
        annots[2] = random.choice(list(reviews.keys()))
    records.append([i, text, *annots])
df = pd.DataFrame(records, columns=["id", "text", "annotator_1", "annotator_2", "annotator_3"])
df.to_csv("data/sample_annotations.csv", index=False)

print("500 records generated successfully!")
