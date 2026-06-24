def get_pain_points(theme):

    pain_points = {

        "Travel & Tourism": [
            "Safety concerns",
            "Finding trusted guides",
            "Lack of travel information"
        ],

        "Property & Housing": [
            "Property fraud",
            "High rental prices",
            "Land verification issues"
        ],

        "Government & Policy": [
            "Lack of awareness",
            "Communication gaps",
            "Public dissatisfaction"
        ],

        "Social Issues": [
            "Public conflicts",
            "Negative sentiment",
            "Community tensions"
        ],

        "Transport & Services": [
            "Complicated procedures",
            "Poor accessibility",
            "Logistics difficulties"
        ],

        "Nature & Wildlife": [
            "Environmental concerns",
            "Lack of awareness",
            "Conservation issues"
        ],

        "Culture & Identity": [
            "Loss of traditions",
            "Low awareness",
            "Cultural preservation"
        ]
    }

    return pain_points.get(theme, [])