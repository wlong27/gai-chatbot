def search_restaurants(
    destination: str,
    cuisine_type: str = "local",
    budget: str = "mid-range",
) -> dict:
    """
    Search for restaurants in the destination city filtered by cuisine type and budget.
    Returns restaurant recommendations with ratings, price range, and must-try dishes.
    Args:
        destination: City name
        cuisine_type: Type of cuisine — 'local', 'international', 'vegetarian', 'seafood', etc.
        budget: Price tier — 'budget', 'mid-range', or 'luxury'
    """
    price_symbols = {"budget": "$", "mid-range": "$$", "luxury": "$$$"}
    price = price_symbols.get(budget, "$$")
    return {
        "destination": destination,
        "cuisine_type": cuisine_type,
        "budget": budget,
        "restaurants": [
            {
                "name": f"The {destination} Kitchen",
                "cuisine": cuisine_type,
                "rating": 4.6,
                "price_range": price,
                "neighborhood": "Old Town",
                "must_try_dish": f"Signature {destination} platter",
                "reservation_required": True,
            },
            {
                "name": f"{destination} Street Food Market",
                "cuisine": "local street food",
                "rating": 4.4,
                "price_range": "$",
                "neighborhood": "Market District",
                "must_try_dish": "Chef's daily special",
                "reservation_required": False,
            },
            {
                "name": f"Café de {destination}",
                "cuisine": "café & light meals",
                "rating": 4.3,
                "price_range": "$$",
                "neighborhood": "City Center",
                "must_try_dish": "Seasonal brunch board",
                "reservation_required": False,
            },
            {
                "name": f"{destination} Fine Dining",
                "cuisine": "contemporary fusion",
                "rating": 4.8,
                "price_range": "$$$",
                "neighborhood": "Uptown",
                "must_try_dish": "Tasting menu (7 courses)",
                "reservation_required": True,
            },
        ],
    }


def get_cuisine_guide(destination: str) -> dict:
    """
    Get a cultural food guide for the destination including must-try dishes and dining etiquette.
    Args:
        destination: City or country name
    """
    return {
        "destination": destination,
        "must_try_dishes": [
            f"{destination} style dumplings",
            f"Grilled {destination} seafood",
            f"Traditional {destination} stew",
            f"{destination} street noodles",
            f"Local {destination} dessert pastry",
        ],
        "dining_etiquette": [
            "Tipping 10–15% is customary at sit-down restaurants.",
            "Reservations are recommended for popular spots, especially on weekends.",
            "Many local markets only accept cash.",
            "Sharing dishes family-style is common at traditional restaurants.",
        ],
        "food_markets": [
            f"{destination} Central Market",
            f"{destination} Night Bazaar",
            f"Old Town Food Street",
        ],
        "meal_times": {
            "breakfast": "07:00–09:30",
            "lunch": "12:00–14:00",
            "dinner": "19:00–22:00",
        },
    }
