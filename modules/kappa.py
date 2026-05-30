from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import cohen_kappa_score

def calculate_kappa(df):

    encoder = LabelEncoder()

    labels = list(
        set(df["annotator_1"])
        | set(df["annotator_2"])
    )

    encoder.fit(labels)

    a1 = encoder.transform(df["annotator_1"])
    a2 = encoder.transform(df["annotator_2"])

    return round(
        cohen_kappa_score(a1, a2),
        3
    )