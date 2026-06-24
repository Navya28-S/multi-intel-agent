def generate_theme(cluster_posts):

    text = " ".join(
        post.title.lower()
        for post in cluster_posts[:20]
    )

    if any(word in text for word in ["travel", "trek", "tour", "trip"]):
        return "Travel & Tourism"

    elif any(word in text for word in ["house", "property", "rent"]):
        return "Property & Housing"

    elif any(word in text for word in ["job", "salary", "career", "work"]):
        return "Jobs & Career"

    elif any(word in text for word in ["startup", "business"]):
        return "Business & Startups"

    elif any(word in text for word in ["government", "policy"]):
        return "Government & Policy"

    elif any(word in text for word in ["food", "restaurant"]):
        return "Food & Lifestyle"

    elif any(word in text for word in ["education", "college", "student"]):
        return "Education"

    elif any(word in text for word in ["health", "doctor", "hospital"]):
        return "Healthcare"

    else:
        return "General Discussion"