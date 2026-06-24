from collections import Counter


def track_trends(clusters):

    trends = []

    for cluster in clusters:

        trends.append({
            "theme": cluster["theme"],
            "count": len(cluster["posts"]),
            "sentiment": cluster["sentiment"]
        })

    trends.sort(
        key=lambda x: x["count"],
        reverse=True
    )

    return trends