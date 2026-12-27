#Airport class that keeps track of airport information
from dataclasses import dataclass

from math import sin
from math import cos
from math import asin
from math import pi
from math import sqrt

@dataclass
class Airport:
    airport_code: str #unique airport code
    airport_name: str #full name of airport
    airport_city: str #city where airport is located
    airport_type: str #medium_airport or large_airport (consistent with OurAirports csv)
    latitude: int     #latitude of airport (coordinates)
    longitude: float    #longitude of airport (coordinates)
