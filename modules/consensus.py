from collections import Counter
def get_consensus(row):
    labels = [
        row["annotator_1"],
        row["annotator_2"],
        row["annotator_3"]
    ]
    return Counter(labels).most_common(1)[0][0]