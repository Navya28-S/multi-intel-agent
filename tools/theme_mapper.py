def map_theme(theme):

    theme = theme.lower()

    # Travel
    if any(word in theme for word in [
        "travel", "trip", "trek", "tourism",
        "himachal", "solo"
    ]):
        return "Travel & Tourism"

    # Property
    elif any(word in theme for word in [
        "property", "land", "rental",
        "housing", "registration", "dehradun"
    ]):
        return "Property & Housing"

    # Government
    elif any(word in theme for word in [
        "government", "policy",
        "education", "school",
        "madarsa", "board"
    ]):
        return "Government & Policy"

    # Nature
    elif any(word in theme for word in [
        "snake", "viper",
        "bird", "wildlife",
        "beautiful", "nature"
    ]):
        return "Nature & Wildlife"

    # Culture
    elif any(word in theme for word in [
        "culture", "history",
        "tradition", "identity",
        "uttarakhand hi", "curious"
    ]):
        return "Culture & Identity"

    # Transportation
    elif any(word in theme for word in [
        "rto", "transferring",
        "registered", "ship"
    ]):
        return "Transport & Services"

    # Social
    elif any(word in theme for word in [
        "crime", "obscenity",
        "demographic", "gujaratis"
    ]):
        return "Social Issues"

    else:
        return theme.title()