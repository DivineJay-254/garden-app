def get_advice_data():
    """
    Returns a dictionary containing gardening advice for each month.

    Structure:
        {
            "january": "Advice text",
            "february": "Advice text",
            ...
        }
    """
    return {
        "january": "Start planning your garden layout and order seeds.",
        "february": "Begin indoor seed starting for early crops.",
        "march": "Prepare garden beds and start planting cool-weather crops.",
        "april": "Plant potatoes, onions, and hardy vegetables.",
        "may": "Transplant seedlings outdoors after frost risk.",
        "june": "Water regularly and mulch to retain soil moisture.",
        "july": "Prune bushes and protect plants from heat stress.",
        "august": "Start fall crops and continue harvesting vegetables.",
        "september": "Collect seeds and prepare soil for fall planting.",
        "october": "Plant garlic and clean up fallen leaves.",
        "november": "Protect plants from frost and prepare compost.",
        "december": "Review your gardening notes and plan for next year."
    }


def get_garden_advice(month):
    """
    Returns gardening advice based on the given month.

    Parameters:
        month (str): The name of the month (e.g., "March", "march").

    Returns:
        str: Gardening advice for the specified month.

    Raises:
        ValueError: If the month is not a valid month name.
    """
    if not isinstance(month, str):
        raise ValueError("Month must be a string.")

    month = month.lower().strip()

    advice_data = get_advice_data()

    if month not in advice_data:
        raise ValueError(
            f"Invalid month '{month}'. Please enter a valid month name."
        )

    return advice_data[month]


# Example usage (optional)
if __name__ == "__main__":
    try:
        user_month = input("Enter a month for gardening advice: ")
        print(get_garden_advice(user_month))
    except ValueError as e:
        print("Error:", e)
