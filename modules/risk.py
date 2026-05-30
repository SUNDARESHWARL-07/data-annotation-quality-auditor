def calculate_risk(df):
    disagreements = 0

    for _, row in df.iterrows():

        labels = [
            row["annotator_1"],
            row["annotator_2"],
            row["annotator_3"]
        ]

        if len(set(labels)) > 1:
            disagreements += 1

    return round(
        disagreements / len(df) * 100,
        2
    )