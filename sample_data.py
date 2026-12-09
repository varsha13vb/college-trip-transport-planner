from modules.trip import Trip
from modules.pickup_point import PickupPoint
from modules.passenger import Passenger
from modules.bus import Bus


# Sample trips
trips = [
    Trip("T01", "College Trip", "Coorg", "20-12-2026"),
    Trip("T02", "Educational Trip", "Mysuru", "25-12-2026")
]


# Sample pickup points
pickup_points = {
    "T01": [
        PickupPoint("P01", "JP Nagar"),
        PickupPoint("P02", "Jayanagar"),
        PickupPoint("P03", "Banashankari"),
        PickupPoint("P04", "Rajajinagar")
    ],

    "T02": [
        PickupPoint("P05", "JP Nagar"),
        PickupPoint("P06", "Jayanagar"),
        PickupPoint("P07", "Banashankari")
    ]
}


# Sample passengers
passengers = {
    "T01": [
        Passenger("101", "Aarav", "JP Nagar"),
        Passenger("102", "Anu", "Jayanagar"),
        Passenger("103", "Ravi", "Banashankari"),
        Passenger("104", "Diya", "Rajajinagar")
    ],

    "T02": [
        Passenger("201", "Kiran", "JP Nagar"),
        Passenger("202", "Priya", "Jayanagar")
    ]
}


# Sample buses
buses = {
    "T01": [
        Bus("KA01AB1234", 10),
        Bus("KA01CD5678", 10)
    ],

    "T02": [
        Bus("KA01EF9012", 8),
        Bus("KA02CD3344", 9)
    ]
}