def calculate_trend_score(num_posts):

    if num_posts >= 200:
        return "Very High"

    elif num_posts >= 100:
        return "High"

    elif num_posts >= 50:
        return "Medium"

    else:
        return "Low"