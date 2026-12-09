
from modules.trip import Trip, TripManager
from modules.pickup_point import PickupPoint, PickupPointManager
from modules.passenger import Passenger, PassengerManager
from modules.bus import Bus, BusManager
from modules.allocation import Allocation
from modules.reports import Report
from sample_data import trips, pickup_points, passengers, buses


class TransportPlanner:
    def __init__(self):

        self.trip_manager = TripManager(trips)
        self.trip_data = {}

        for trip in trips:

            trip_id = trip.trip_id

            self.trip_data[trip_id] = {
                "pickup_manager": PickupPointManager(
                    pickup_points.get(trip_id, [])
                ),
                "passenger_manager": PassengerManager(
                    passengers.get(trip_id, [])
                ),
                "bus_manager": BusManager(
                    buses.get(trip_id, [])
                ),
                "allocation": Allocation(),
                "report": Report()
            }


    def create_trip(self):

        trip_id = input("Enter Trip ID: ")

        for trip in self.trip_manager.trips:
            if trip.trip_id == trip_id:
                print("Trip ID already exists!")
                return

        trip_name = input("Enter Trip Name: ")
        destination = input("Enter Destination: ")
        trip_date = input("Enter Trip Date: ")

        trip = Trip(trip_id, trip_name, destination, trip_date)

        self.trip_manager.trips.append(trip)

        self.trip_data[trip_id] = {
            "pickup_manager": PickupPointManager(),
            "passenger_manager": PassengerManager(),
            "bus_manager": BusManager(),
            "allocation": Allocation(),
            "report": Report()
        }

        print("Trip created successfully!")

    def view_trips(self):

        self.trip_manager.view_trips()

    def select_trip(self):

        if not self.trip_manager.trips:
            print("Please create a trip first.")
            return None

        self.view_trips()

        trip_id = input("\nEnter Trip ID: ")

        if trip_id not in self.trip_data:
            print("Invalid Trip ID!")
            return None

        return trip_id

    def add_pickup_point(self):

        trip_id = self.select_trip()

        if trip_id is None:
            return

        data = self.trip_data[trip_id]

        data["pickup_manager"].add_pickup_point()
        data["allocation"].allocations = {}

    def view_pickup_points(self):

        trip_id = self.select_trip()

        if trip_id is None:
            return

        self.trip_data[trip_id]["pickup_manager"].view_pickup_points()

    def add_passenger(self):

        trip_id = self.select_trip()

        if trip_id is None:
            return

        data = self.trip_data[trip_id]

        pickup_points = data["pickup_manager"].pickup_points

        if not pickup_points:
            print("Please add approved pickup points first.")
            return

        data["passenger_manager"].add_passenger(pickup_points)
        data["allocation"].allocations = {}

    def view_passengers(self):

        trip_id = self.select_trip()

        if trip_id is None:
            return

        self.trip_data[trip_id]["passenger_manager"].view_passengers()

    def add_bus(self):

        trip_id = self.select_trip()

        if trip_id is None:
            return

        data = self.trip_data[trip_id]

        data["bus_manager"].add_bus()
        data["allocation"].allocations = {}

    def view_buses(self):

        trip_id = self.select_trip()

        if trip_id is None:
            return

        self.trip_data[trip_id]["bus_manager"].view_buses()

    def group_passengers(self):

        trip_id = self.select_trip()

        if trip_id is None:
            return

        data = self.trip_data[trip_id]

        groups = data["allocation"].group_passengers(
            data["passenger_manager"].passengers
        )

        if not groups:
            print("No passengers available.")

        else:
            print("\n===== PASSENGER GROUPS =====")

            for pickup, group in groups.items():
                print(pickup, ":", len(group), "passengers")

    def allocate_passengers(self):

        trip_id = self.select_trip()

        if trip_id is None:
            return

        data = self.trip_data[trip_id]

        data["allocation"].allocations = {}

        allocations = data["allocation"].allocate_buses(
            data["passenger_manager"].passengers,
            data["bus_manager"].buses
        )

        if allocations:
            print("Bus allocation completed!")

    def generate_passenger_lists(self):

        trip_id = self.select_trip()

        if trip_id is None:
            return

        data = self.trip_data[trip_id]

        if not data["allocation"].allocations:
            print("Please allocate passengers first.")

        else:
            data["report"].generate_passenger_lists(
                data["allocation"].allocations,
                data["bus_manager"].buses
            )


# Create planner object

planner = TransportPlanner()


# Main menu

while True:

    print("\n===== COLLEGE TRIP TRANSPORT PLANNER =====")

    print("1. Create Trip")
    print("2. View Trips")
    print("3. Add Pickup Points")
    print("4. View Pickup Points")
    print("5. Add Passenger")
    print("6. View Passengers")
    print("7. Add Bus")
    print("8. View Buses")
    print("9. Group Passengers")
    print("10. Allocate Passengers")
    print("11. Generate Passenger Lists")
    print("12. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        planner.create_trip()

    elif choice == "2":
        planner.view_trips()

    elif choice == "3":
        planner.add_pickup_point()

    elif choice == "4":
        planner.view_pickup_points()

    elif choice == "5":
        planner.add_passenger()

    elif choice == "6":
        planner.view_passengers()

    elif choice == "7":
        planner.add_bus()

    elif choice == "8":
        planner.view_buses()

    elif choice == "9":
        planner.group_passengers()

    elif choice == "10":
        planner.allocate_passengers()

    elif choice == "11":
        planner.generate_passenger_lists()

    elif choice == "12":
        print("Thank you for using the planner!")
        break

    else:
        print("Invalid choice! Try again.")
