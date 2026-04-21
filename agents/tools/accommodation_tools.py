def search_hotels(
    destination: str,
    check_in: str,
    check_out: str,
    budget: str = "mid-range",
) -> dict:
    """
    Search for available hotels in the given destination.
    Returns a list of hotel options with name, price per night, rating, and amenities.
    Args:
        destination: City or region name (e.g. 'Tokyo')
        check_in: Check-in date in YYYY-MM-DD format
        check_out: Check-out date in YYYY-MM-DD format
        budget: Price tier — 'budget', 'mid-range', or 'luxury'
    """
    price_map = {"budget": (60, 90, 120), "mid-range": (150, 200, 250), "luxury": (400, 600, 900)}
    prices = price_map.get(budget, price_map["mid-range"])
    return {
        "destination": destination,
        "check_in": check_in,
        "check_out": check_out,
        "budget_tier": budget,
        "hotels": [
            {
                "name": f"{destination} Grand Hotel",
                "price_per_night_usd": prices[0],
                "rating": 4.5,
                "neighborhood": "City Center",
                "amenities": ["WiFi", "Breakfast included", "Pool", "Gym"],
                "booking_url": f"https://example.com/hotels/{destination.lower().replace(' ', '-')}-grand",
            },
            {
                "name": f"{destination} Boutique Inn",
                "price_per_night_usd": prices[1],
                "rating": 4.2,
                "neighborhood": "Old Town",
                "amenities": ["WiFi", "Bar", "Rooftop terrace"],
                "booking_url": f"https://example.com/hotels/{destination.lower().replace(' ', '-')}-boutique",
            },
            {
                "name": f"{destination} Premier Suites",
                "price_per_night_usd": prices[2],
                "rating": 4.8,
                "neighborhood": "Business District",
                "amenities": ["WiFi", "Spa", "Restaurant", "Concierge", "Airport shuttle"],
                "booking_url": f"https://example.com/hotels/{destination.lower().replace(' ', '-')}-premier",
            },
        ],
    }


def get_hotel_details(hotel_name: str, destination: str) -> dict:
    """
    Retrieve detailed information about a specific hotel including room types and policies.
    Args:
        hotel_name: Exact hotel name as returned by search_hotels
        destination: City where the hotel is located
    """
    return {
        "hotel_name": hotel_name,
        "destination": destination,
        "address": f"123 Main Street, {destination}",
        "rooms": [
            {"type": "Standard", "price_usd": 150, "capacity": 2},
            {"type": "Deluxe", "price_usd": 220, "capacity": 2},
            {"type": "Suite", "price_usd": 380, "capacity": 4},
        ],
        "check_in_time": "15:00",
        "check_out_time": "11:00",
        "cancellation_policy": "Free cancellation up to 48 hours before check-in.",
    }
