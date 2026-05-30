# modules/visualizations.py

import pandas as pd

def agreement_matrix(df):

    annotators = [
        "annotator_1",
        "annotator_2",
        "annotator_3"
    ]

    matrix = []

    for a in annotators:

        row = []

        for b in annotators:

            agreement = (
                (df[a] == df[b]).sum()
                / len(df)
            ) * 100

            row.append(round(agreement, 2))

        matrix.append(row)

    return pd.DataFrame(
        matrix,
        index=annotators,
        columns=annotators
    )