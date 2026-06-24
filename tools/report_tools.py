import json
from datetime import datetime


def save_report(report):

    clean_report = []

    for rank, cluster in enumerate(report, start=1):

        cluster_copy = {

            "rank": rank,

            "theme": cluster["theme"],

            "sentiment": cluster["sentiment"],

            "summary": cluster["summary"],

            "topics": list(
                dict.fromkeys(cluster["topics"])
            ),

            "recommendations": cluster["recommendations"],

            "pain_points": cluster["pain_points"],

            "business_opportunities":
                cluster["business_opportunities"],

            "trend_score": cluster["trend_score"],

            "startup_ideas":
                cluster["startup_ideas"][:3],

            "llm_insights":
                cluster["llm_insights"],

            "post_count":
                len(cluster["posts"]),

            "top_posts":
                list(
                    dict.fromkeys(
                        post.title for post in cluster["posts"]
                    )
                )[:5]

        }

        clean_report.append(cluster_copy)

    output = {

        "generated_at":
            datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            ),

        "total_themes":
            len(clean_report),

        "total_posts":
            sum(
                cluster["post_count"]
                for cluster in clean_report
            ),

        "themes":
            clean_report
    }

    with open(
            "market_report.json",
            "w",
            encoding="utf-8"
    ) as file:

        json.dump(
            output,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("\nReport saved as market_report.json")