from mock_db import flights, hotels, attractions
import random

def select_flight(budget: int):
    return flights[0] if budget < 400000 else flights[1]


def select_hotel(budget: int, days: int, flight_price: int):
    remaining = budget - flight_price
    return hotels[1] if (remaining / days) > 70000 else hotels[0]


def select_attractions(days: int):
    return random.sample(attractions, k=min(len(attractions), days * 2))


def create_plan(budget: int, days: int):
    flight = select_flight(budget)
    hotel = select_hotel(budget, days, flight.price)
    attraction_list = select_attractions(days)

    return flight, hotel, attraction_list