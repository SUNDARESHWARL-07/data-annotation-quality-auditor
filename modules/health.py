def dataset_health(agreement, risk):

    score = agreement - (risk * 0.5)

    if score < 0:
        score = 0

    return round(score, 2)