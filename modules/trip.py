
class Trip:
    def __init__(self, trip_id, trip_name, destination, trip_date):
        self.trip_id = trip_id
        self.trip_name = trip_name
        self.destination = destination
        self.trip_date = trip_date


class TripManager:
    def __init__(self, trips=None):
        self.trips = trips if trips is not None else []

    def add_trip(self):
        trip_id = input("Enter Trip ID: ")
        trip_name = input("Enter Trip Name: ")
        destination = input("Enter Trip Destination: ")
        trip_date = input("Enter Trip Date: ")

        trip = Trip(trip_id, trip_name, destination, trip_date)
        self.trips.append(trip)

        print("Trip created successfully!")

    def view_trips(self):
        if not self.trips:
            print("No trips available.")
            return

        print("\n===== TRIP DETAILS =====")

        for trip in self.trips:
            print(
                "Trip ID:", trip.trip_id,
                "| Name:", trip.trip_name,
                "| Destination:", trip.destination,
                "| Date:", trip.trip_date
            )
