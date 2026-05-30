def detect_conflicts(df):

    conflicts = []

    for _, row in df.iterrows():

        if row["consensus_label"] != row["ai_recommendation"]:

            conflicts.append({
                "id": row["id"],
                "text": row["text"],
                "consensus": row["consensus_label"],
                "ai": row["ai_recommendation"]
            })

    return conflicts