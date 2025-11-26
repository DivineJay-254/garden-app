# garden_advice.py

"""
Garden Advice App
-----------------
This script gives gardening advice based on the month and the season.

TODO:
- Add proper documentation for each function.
- Replace hardcoded month-to-season mapping with a reusable data structure.
- Refactor repeated logic to make the code cleaner.
- Optional: Add support for different climate zones in the future.
"""

# Hardcoded month and season advice dictionary
# TODO: Move this dictionary into a separate function or config file.
ADVICE = {
    "January": "Prepare soil and plan your garden layout.",
    "February": "Start early seedlings indoors.",
    "March": "Plant cool-season crops like spinach and lettuce.",
    "April": "Great time to plant herbs and prune shrubs.",
    "May": "Plant warm-weather crops such as tomatoes.",
    "June": "Mulch your garden and water regularly.",
    "July": "Watch for pests and harvest early crops.",
    "August": "Continue harvesting and start fall crops.",
    "September": "Plant garlic and prepare soil for next season.",
    "October": "Rake leaves and add them to compost.",
    "November": "Protect plants from frost.",
    "December": "Clean tools and plan next year's garden."
}

def get_garden_advice(month):
    """
    Returns gardening advice for a given month.

    TODO:
    - Add error handling for invalid months.
    - Improve documentation to explain expected input format.
    """
    month = month.capitalize()
    if month in ADVICE:
        return ADVICE[month]
    else:
        return "No advice available for this month."

def main():
    """
    Main program loop.

    TODO:
    - Refactor input() into a separate function for better testability.
    - Add unit tests in the future.
    """
    print("Welcome to the Garden Advice App!")
    month = input("Enter a month to receive gardening advice: ")
    print(get_garden_advice(month))

if __name__ == "__main__":
    main()
