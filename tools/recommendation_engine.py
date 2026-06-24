def get_recommendations(theme):

    recommendations = {

        "Travel & Tourism": [
            "Improve tourism information",
            "Provide safe travel guides",
            "Recommend popular destinations"
        ],

        "Government & Policy": [
            "Increase policy awareness",
            "Improve public communication",
            "Monitor citizen feedback"
        ],

        "Nature & Wildlife": [
            "Promote eco-awareness",
            "Encourage conservation programs",
            "Track biodiversity trends"
        ],

        "Social Issues": [
            "Investigate root causes",
            "Collect community feedback",
            "Prioritize issue resolution"
        ],

        "Culture & Identity": [
            "Promote cultural awareness",
            "Preserve traditions",
            "Support local communities"
        ],

        "Property & Housing": [
            "Provide legal verification services",
            "Create property authenticity tools",
            "Educate buyers about fraud risks"
        ],

        "Transport & Services": [
            "Simplify procedures",
            "Improve accessibility",
            "Enhance logistics services"
        ]
    }

    return recommendations.get(
        theme,
        [
            "Monitor discussions",
            "Encourage engagement",
            "Track future trends"
        ]
    )