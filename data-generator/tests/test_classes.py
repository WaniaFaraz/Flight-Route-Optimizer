"""
Tests for individual components that are not part of the main generator script, such as:
classes, their functions, etc.
"""

import pytest
from airport import Airport


#Test 1: Testing the haversine function using 2 airport objects
airport1 = Airport("KHI", "Jinnah International Airport", "Karachi", "large_airport", 24.906500, 67.160797)
airport2 = Airport("YUL", "Pierre Elliott Trudeau International Airport", "Montreal", "large_airport", 45.467837, -73.742294)

def test_haversine():
    distance = airport1.haversine_distance(airport2)
    assert distance == pytest.approx(11247.79)
