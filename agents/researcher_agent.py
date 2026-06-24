from tools.recommendation_engine import get_recommendations
from tools.pain_point_engine import get_pain_points
from tools.business_opportunity_engine import get_business_opportunities
from tools.trend_score_engine import get_trend_score
from tools.startup_generator import get_startup_ideas
from tools.llm_tools import generate_insights


class ResearcherAgent:

    def run(self, clusters):

        print("\nResearcher Agent Running...")

        for cluster in clusters:

            theme = cluster["theme"]

            # Recommendations
            cluster["recommendations"] = get_recommendations(theme)

            # Pain points
            cluster["pain_points"] = get_pain_points(theme)

            # Business opportunities
            cluster["business_opportunities"] = get_business_opportunities(theme)

            # Trend score
            cluster["trend_score"] = get_trend_score(
                len(cluster["posts"]),
                cluster["sentiment"]
            )

            # Startup ideas (KEEP OLD LOGIC)
            cluster["startup_ideas"] = get_startup_ideas(theme)

            # Summary
            cluster["summary"] = (
                f"This theme contains {len(cluster['posts'])} related discussions."
            )

            # Topics
            cluster["topics"] = [
                post.title for post in cluster["posts"][:3]
            ]

            # LLM insights (NEW FEATURE)
            cluster["llm_insights"] = generate_insights(
                cluster["theme"],
                [post.title for post in cluster["posts"]]
            )

        return clusters