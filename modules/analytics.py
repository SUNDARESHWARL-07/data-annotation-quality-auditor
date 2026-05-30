def workforce_summary(scores):
    best = max(scores, key=scores.get)
    worst = min(scores, key=scores.get)
    return {
        "best": best,
        "best_score": scores[best],
        "worst": worst,
        "worst_score": scores[worst]
    }