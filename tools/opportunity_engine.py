def get_opportunities(theme):

    opportunities = {

        "Travel & Tourism": [
            "Women-only travel packages",
            "AI itinerary planner",
            "Verified trekking guide platform"
        ],

        "Property & Housing": [
            "Property verification platform",
            "Rental price analytics",
            "Legal documentation service"
        ],

        "Government & Policy": [
            "Citizen feedback portal",
            "Policy awareness app",
            "Public issue dashboard"
        ],

        "Social Issues": [
            "Community awareness campaigns",
            "Sentiment monitoring tools",
            "Public grievance platform"
        ],

        "Culture & Identity": [
            "Cultural events platform",
            "Digital heritage archive",
            "Regional language learning app"
        ],

        "Transport & Services": [
            "Vehicle transfer assistant",
            "Logistics marketplace",
            "Public services portal"
        ],

        "Nature & Wildlife": [
            "Eco-tourism platform",
            "Wildlife awareness app",
            "Nature photography community"
        ]
    }

    return opportunities.get(
        theme,
        ["Monitor trend", "Community engagement"]
    )