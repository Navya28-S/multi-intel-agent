def get_startup_ideas(theme):

    startup_ideas = {

        "Travel & Tourism": [
            {
                "name": "Women-only Trek Platform",
                "problem": "Solo travelers struggle to find trusted groups.",
                "solution": "Verified women-only trekking and travel platform.",
                "users": "Women travelers",
                "revenue": "Booking commissions",
                "potential": "High"
            },

            {
                "name": "AI Itinerary Planner",
                "problem": "Trip planning is time-consuming.",
                "solution": "AI-generated personalized travel plans.",
                "users": "Tourists",
                "revenue": "Subscriptions",
                "potential": "High"
            }
        ],

        "Property & Housing": [
            {
                "name": "Property Verification Platform",
                "problem": "Property fraud is common.",
                "solution": "Online land and document verification.",
                "users": "Home buyers",
                "revenue": "Verification fees",
                "potential": "High"
            }
        ],

        "Government & Policy": [
            {
                "name": "Citizen Feedback Portal",
                "problem": "Poor communication between government and citizens.",
                "solution": "Public issue reporting platform.",
                "users": "Citizens",
                "revenue": "Government contracts",
                "potential": "Medium"
            }
        ],

        "Social Issues": [
            {
                "name": "Public Grievance App",
                "problem": "People lack proper complaint channels.",
                "solution": "Community complaint and awareness platform.",
                "users": "General public",
                "revenue": "Ads and partnerships",
                "potential": "Medium"
            }
        ],

        "Transport & Services": [
            {
                "name": "Smart Transport Assistant",
                "problem": "Transport procedures are complicated.",
                "solution": "Digital assistant for transport services.",
                "users": "Vehicle owners",
                "revenue": "Premium subscriptions",
                "potential": "Medium"
            }
        ],

        "Nature & Wildlife": [
            {
                "name": "Eco-Tourism Platform",
                "problem": "Lack of awareness about nature tourism.",
                "solution": "Platform for eco-friendly tourism experiences.",
                "users": "Travelers",
                "revenue": "Booking commissions",
                "potential": "High"
            }
        ],

        "Culture & Identity": [
            {
                "name": "Digital Heritage Archive",
                "problem": "Traditional culture is being lost.",
                "solution": "Online archive for preserving culture.",
                "users": "Students and researchers",
                "revenue": "Memberships and donations",
                "potential": "Medium"
            }
        ]
    }

    return startup_ideas.get(theme, [])