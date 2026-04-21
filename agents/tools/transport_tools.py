def search_flights(
    origin: str,
    destination: str,
    departure_date: str,
    return_date: str = None,
) -> dict:
    """
    Search for available flights between two cities.
    Returns flight options with airline, price, duration, and number of stops.
    Args:
        origin: Departure city or airport code
        destination: Arrival city or airport code
        departure_date: Date in YYYY-MM-DD format
        return_date: Optional return date for round trips (YYYY-MM-DD)
    """
    return {
        "origin": origin,
        "destination": destination,
        "departure_date": departure_date,
        "return_date": return_date,
        "flights": [
            {
                "airline": "Global Air",
                "flight_number": "GA 401",
                "departure_time": "08:00",
                "arrival_time": "14:30",
                "duration_hours": 6.5,
                "stops": 0,
                "price_usd": 520,
                "class": "economy",
            },
            {
                "airline": "SkyConnect",
                "flight_number": "SC 210",
                "departure_time": "11:15",
                "arrival_time": "19:45",
                "duration_hours": 8.5,
                "stops": 1,
                "price_usd": 340,
                "class": "economy",
            },
            {
                "airline": "Global Air",
                "flight_number": "GA 403",
                "departure_time": "22:00",
                "arrival_time": "07:00",
                "duration_hours": 9.0,
                "stops": 0,
                "price_usd": 890,
                "class": "business",
            },
        ],
    }


def search_trains(origin: str, destination: str, travel_date: str) -> dict:
    """
    Search for train services between two cities including high-speed and regional rail.
    Args:
        origin: Departure city
        destination: Destination city
        travel_date: Date in YYYY-MM-DD format
    """
    return {
        "origin": origin,
        "destination": destination,
        "travel_date": travel_date,
        "trains": [
            {
                "operator": "National Rail",
                "service_name": "Express Intercity",
                "departure": "07:30",
                "arrival": "10:00",
                "duration_minutes": 150,
                "price_usd": 85,
                "seat_types": ["Standard", "First Class"],
            },
            {
                "operator": "National Rail",
                "service_name": "Regional Connector",
                "departure": "13:00",
                "arrival": "16:30",
                "duration_minutes": 210,
                "price_usd": 55,
                "seat_types": ["Standard"],
            },
        ],
    }


def search_car_rentals(destination: str, pickup_date: str, return_date: str) -> dict:
    """
    Search for car rental options at the destination.
    Args:
        destination: City or airport for pickup
        pickup_date: Pickup date in YYYY-MM-DD format
        return_date: Return date in YYYY-MM-DD format
    """
    return {
        "destination": destination,
        "pickup_date": pickup_date,
        "return_date": return_date,
        "rentals": [
            {
                "company": "AutoRent",
                "car_type": "economy",
                "price_per_day_usd": 35,
                "includes_insurance": True,
                "pickup_location": f"{destination} International Airport",
            },
            {
                "company": "DriveEasy",
                "car_type": "sedan",
                "price_per_day_usd": 55,
                "includes_insurance": True,
                "pickup_location": f"{destination} City Center",
            },
            {
                "company": "AutoRent",
                "car_type": "SUV",
                "price_per_day_usd": 80,
                "includes_insurance": False,
                "pickup_location": f"{destination} International Airport",
            },
        ],
    }
