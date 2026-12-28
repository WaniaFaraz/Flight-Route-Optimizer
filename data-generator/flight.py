#Flight Dataclass
from dataclasses import dataclass
from dataclasses import field
from dataclasses import ClassVar, Final
from airport import Airport

@dataclass
class Flight:
    """ Flight class that keeps track of important information about a single flight,
    from one city to another, not bidirectional"""
    flight_number: str          #unique flight number
    airline: str                #full name of airline
    departure_time: int         #departure time in UTC
    departure: Airport          #Airport object of departure
    arrival: Airport            #Airport object of arrival
    #set internally, excluded from init
    departure_city: str = field(init=False)     #city of departure
    arrival_city: str = field(init=False)       #city of arrival
    departure_airport: str = field(init=False)  #departure airport IATA code
    arrival_airport: str = field(init=False)    #arrival airport IATA code
    arrival_time: int                           #arrival time in UTC
    duration: int                               #duration in minutes
    cruise_speed: float = field(init=False)     #cruise speed of this specific flight
    #static variables
    SLOW_SPEED: ClassVar[Final[float]] = 967.78    #speed in km/h aircraft for small flights, or smaller airplanes
    FAST_SPEED: ClassVar[Final[float]] = 1041.3    #speed in km/h of aircraft for large flights, or larger airplanes

    def __post_init__(self):
        """Setting variables that rely on other variables, automatically calculate for consistency"""
        self.departure_city = self.departure.city
        self.arrival_city = self.arrival.city
        self.departure_airport = self.departure.IATA_code
        self.arrival_airport = self.arrival.IATA_code

        #calculate distance and then duration
        self.distance = self.departure.haversine_distance(self.arrival)
        if self.distance >= 5800: #roughly a 6 hour flight with the slow speed, and 5.5 hours with the high speed
            #classify as long haul flight, with higher speed
            self.cruise_speed = self.FAST_SPEED 
        else:
            #Not a long haul flight, different speed
            self.cruise_speed = self.SLOW_SPEED

        duration_in_hours = self.cruise_speed/self.distance
        duration_in_minutes = duration_in_hours * 60
        duration_in_minutes = round((duration_in_minutes/5)) * 5 #round to the nearest multiple of 5
        #Add 35 minute taxi and landing buffer
        self.duration = duration_in_minutes + 35
        self.arrival_time = self.departure_time + self.duration

    

    

       