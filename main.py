from agents.scout_agent import ScoutAgent
from agents.analyst_agent import AnalystAgent
from agents.researcher_agent import ResearcherAgent
from agents.reporter_agent import ReporterAgent
from tools.report_tools import save_report
from tools.pdf_tools import generate_pdf


def main():

    print("=== MARKET INTELLIGENCE SYSTEM ===\n")

    # Create Agent Objects
    scout = ScoutAgent()
    analyst = AnalystAgent()
    researcher = ResearcherAgent()
    reporter = ReporterAgent()

    # Step 1: Collect Posts
    posts = scout.run()

    # Step 2: Analyze Posts
    clusters = analyst.run(posts)

    # Step 3: Research Themes
    clusters = researcher.run(clusters)

    # Step 4: Generate Report
    report = reporter.run(clusters)

    # Step 5: Display Report
    print(report)

    # Step 6: Save Report to File
    save_report(report)
    generate_pdf()

    print("\nReport saved successfully!")


if __name__ == "__main__":
    main()