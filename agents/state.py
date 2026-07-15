from typing import TypedDict

class TravelState(TypedDict):
    query: str
    location_query: str

    preference: list[str]
    location: list[str]
    climate: list[str]
    weather: list[str]
    travel_time: list[str]
    cost_culinary: list[int]
    cost_accom: list[int]

    final_preference: str
    final_location: str
    final_climate: str
    final_weather: str