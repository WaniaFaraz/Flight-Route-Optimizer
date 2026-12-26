#Airport class that keeps track of airport information
from dataclasses import dataclass

@dataclass
class Airport:
    airport_code: str #unique airport code
    airport_name: str #full name of airport
    airport_city: str #city where airport is located
    airport_type: str #medium_airport or large_airport (consistent with OurAirports csv)

    