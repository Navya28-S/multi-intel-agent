class ReporterAgent:

    def run(self, clusters):

        print("\n" + "=" * 50)
        print("MARKET INTELLIGENCE REPORT")
        print("=" * 50)

        sorted_clusters = sorted(
            clusters,
            key=lambda x: len(x["posts"]),
            reverse=True
        )

        print("\nTOP TRENDS")
        print("-" * 30)

        for i, cluster in enumerate(sorted_clusters[:5], start=1):
            print(
                f"{i}. {cluster['theme']} "
                f"({len(cluster['posts'])} posts, {cluster['sentiment']})"
            )

        for cluster in sorted_clusters:

            print("\n")
            print("=" * 50)
            print(cluster["theme"])
            print("=" * 50)

            print("\nSentiment:", cluster["sentiment"])

            print("\nSummary:")
            print(cluster["summary"])

            print("\nTopics:")
            for topic in cluster["topics"]:
                print("-", topic)

            print("\nRecommendations:")
            for recommendation in cluster["recommendations"]:
                print("-", recommendation)

            print("\nPain Points:")
            for pain_point in cluster["pain_points"]:
                print("-", pain_point)

            print("\nBusiness Opportunities:")
            for opportunity in cluster["business_opportunities"]:
                print("-", opportunity)

            print("\nTrend Score:", cluster["trend_score"])

            # STARTUP IDEAS
            print("\nSTARTUP IDEAS")
            print("-" * 20)

            for idea in cluster["startup_ideas"]:

                print("\nIdea:", idea["name"])
                print("Problem:", idea["problem"])
                print("Solution:", idea["solution"])
                print("Target Users:", idea["users"])
                print("Revenue Model:", idea["revenue"])
                print("Potential:", idea["potential"])

            # LLM INSIGHTS
            print("\nLLM INSIGHTS")
            print("-" * 20)
            print(cluster["llm_insights"])

        return sorted_clusters