#Flight Dataclass
from dataclasses import dataclass

@dataclass
class Flight:
    """ Flight class that keeps track of important information about a single flight,
    from one city to another, not bidirectional"""
    flight_number: str          #unique flight number
    airline: str                #full name of airline
    departure_time: int         #departure time in UTC
    arrival_time: int           #arrival time in UTC
    duration: int               #duration in minutes
    departure_city: str         #city of departure
    arrival_city: str           #city of arrival

    
    