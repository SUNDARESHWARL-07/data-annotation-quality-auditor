def detect_noisy_labels(df):

    noisy_rows = []

    for _, row in df.iterrows():

        labels = [
            row["annotator_1"],
            row["annotator_2"],
            row["annotator_3"]
        ]

        if len(set(labels)) > 1:

            noisy_rows.append({
                "id": row["id"],
                "text": row["text"],
                "labels": labels
            })

    return noisy_rows