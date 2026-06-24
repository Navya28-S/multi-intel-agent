def get_trend_score(post_count, sentiment):

    if post_count >= 100 and sentiment == "Positive":
        return "High"

    elif post_count >= 50:
        return "Medium"

    else:
        return "Low"