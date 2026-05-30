

import pandas as pd

def calculate_agreement(df):

    total = len(df)

    agreement_count = 0

    for _, row in df.iterrows():

        labels = [
            row["annotator_1"],
            row["annotator_2"],
            row["annotator_3"]
        ]

        if len(set(labels)) == 1:
            agreement_count += 1

    return round((agreement_count / total) * 100, 2)