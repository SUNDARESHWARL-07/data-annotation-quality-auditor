import pandas as pd

def annotator_reliability(df):

    scores = {}

    for annotator in ["annotator_1", "annotator_2", "annotator_3"]:

        matches = 0

        for _, row in df.iterrows():

            labels = [
                row["annotator_1"],
                row["annotator_2"],
                row["annotator_3"]
            ]

            majority = max(set(labels), key=labels.count)

            if row[annotator] == majority:
                matches += 1

        scores[annotator] = round(
            matches / len(df) * 100,
            2
        )

    return scores