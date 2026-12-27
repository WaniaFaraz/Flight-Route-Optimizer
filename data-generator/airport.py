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

    def haversine_distance(self, other_airport):
        """Finds the distance between two airports from their longitudes and latitudes using the Haversine formula"""
        r = 6371 #radius of the earth in km

        #Convert both latitudes into radians
        lat_1_rad = self.latitude * (pi/180.0)
        lat_2_rad = other_airport.latitude * (pi/180.0)

        delta_latitude = (self.latitude - other_airport.latitude) * (pi/180.0) #distance between both latitudes
        delta_longitude = (self.longitude - other_airport.longitude) * (pi/180.0) #distance between both longitudes

        sin_latitudes = sin(delta_latitude/2)
        sin_longitudes = sin(delta_longitude/2)
        cos_lat_1 = cos(lat_1_rad)
        cos_lat_2 = cos(lat_2_rad)
        cos_lat_product = cos_lat_1 * cos_lat_2

        for_root = pow(sin_latitudes, 2) + (cos_lat_product * pow(sin_longitudes, 2))
        root = sqrt(for_root)
        distance = 2*r*asin(root)
        return distance


    