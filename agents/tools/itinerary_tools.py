def build_itinerary(
    destination: str,
    duration_days: int,
    interests: str = "general sightseeing",
    hotels: list = None,
    transport: list = None,
    restaurants: list = None,
) -> dict:
    """
    Build a structured day-by-day itinerary for the trip.
    Combines destination, duration, and traveler interests into a detailed plan.
    Args:
        destination: Travel destination city
        duration_days: Number of days for the trip
        interests: Traveler interests to personalize activities (e.g. 'history, food, hiking')
        hotels: Optional list of accommodation options from AccommodationAgent
        transport: Optional list of transport options from TransportAgent
        restaurants: Optional list of restaurant recommendations from FoodAgent
    """
    activities = [
        (f"{destination} Old Town walking tour", f"{destination} Historic Quarter", 3.0),
        (f"Visit {destination} National Museum", "Museum District", 2.5),
        (f"{destination} local market exploration", "Central Market", 2.0),
        (f"Day trip to nearby {destination} countryside", "Outskirts", 5.0),
        (f"{destination} cooking class", "Culinary School", 3.0),
        (f"Sunset viewpoint at {destination} Hill", "Scenic Overlook", 1.5),
        (f"{destination} art gallery tour", "Arts District", 2.0),
        (f"Boat tour along {destination} river", "Waterfront", 2.5),
    ]
    restaurant_names = ["The Local Kitchen", f"{destination} Street Food Market", "Café Central", f"{destination} Fine Dining"]
    if restaurants:
        restaurant_names = [r.get("name", restaurant_names[i % len(restaurant_names)]) for i, r in enumerate(restaurants[:4])]

    days = []
    for day in range(1, duration_days + 1):
        morning_idx = (day - 1) * 2 % len(activities)
        afternoon_idx = ((day - 1) * 2 + 1) % len(activities)
        evening_restaurant = restaurant_names[(day - 1) % len(restaurant_names)]
        days.append({
            "day": day,
            "morning": {
                "activity": activities[morning_idx][0],
                "location": activities[morning_idx][1],
                "duration_hours": activities[morning_idx][2],
            },
            "afternoon": {
                "activity": activities[afternoon_idx][0],
                "location": activities[afternoon_idx][1],
                "duration_hours": activities[afternoon_idx][2],
            },
            "evening": {
                "restaurant": evening_restaurant,
                "cuisine": "local",
            },
            "accommodation": hotels[0].get("name", f"{destination} Grand Hotel") if hotels else f"{destination} Grand Hotel",
            "transport_notes": "Use public transit or taxi between attractions.",
        })

    return {
        "destination": destination,
        "duration_days": duration_days,
        "interests": interests,
        "days": days,
        "total_estimated_cost_usd": duration_days * 250,
    }


def format_day_plan(day_data: dict, day_number: int) -> str:
    """
    Format a single day's plan into a readable markdown string for display.
    Args:
        day_data: A single day dict as returned inside build_itinerary's 'days' list
        day_number: The day number (1-indexed)
    """
    morning = day_data.get("morning", {})
    afternoon = day_data.get("afternoon", {})
    evening = day_data.get("evening", {})
    accommodation = day_data.get("accommodation", "")
    transport_notes = day_data.get("transport_notes", "")

    return (
        f"## Day {day_number}\n\n"
        f"**Morning:** {morning.get('activity', '')} at {morning.get('location', '')} "
        f"({morning.get('duration_hours', '')} hrs)\n\n"
        f"**Afternoon:** {afternoon.get('activity', '')} at {afternoon.get('location', '')} "
        f"({afternoon.get('duration_hours', '')} hrs)\n\n"
        f"**Evening:** Dinner at {evening.get('restaurant', '')} ({evening.get('cuisine', '')} cuisine)\n\n"
        f"**Stay:** {accommodation}\n\n"
        f"**Getting around:** {transport_notes}\n"
    )
