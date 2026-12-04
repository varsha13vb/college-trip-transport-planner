
from modules.passenger import Passenger, PassengerManager
from modules.bus import Bus, BusManager
from modules.allocation import Allocation
from modules.reports import Report


class TransportPlanner:

    def __init__(self, passengers, buses):

        self.passenger_manager = PassengerManager(passengers)
        self.bus_manager = BusManager(buses)
        self.allocation = Allocation()
        self.report = Report()

    def add_passenger(self):

        self.passenger_manager.add_passenger()

        # Reset previous allocation
        self.allocation.allocations = {}

    def view_passengers(self):
        self.passenger_manager.view_passengers()

    def add_bus(self):

        self.bus_manager.add_bus()

        # Reset previous allocation
        self.allocation.allocations = {}

    def view_buses(self):
        self.bus_manager.view_buses()

    def group_passengers(self):

        groups = self.allocation.group_passengers(
            self.passenger_manager.passengers
        )

        if not groups:
            print("No passengers available.")

        else:
            print("\n===== PASSENGER GROUPS =====")

            for pickup, group in groups.items():
                print(pickup, ":", len(group), "passengers")

    def allocate_passengers(self):

        # Reset previous allocation
        self.allocation.allocations = {}

        allocations = self.allocation.allocate_buses(
            self.passenger_manager.passengers,
            self.bus_manager.buses
        )

        if allocations:
            print("Bus allocation completed!")

    def generate_passenger_lists(self):

        if not self.allocation.allocations:
            print("Please allocate passengers first.")

        else:
            self.report.generate_passenger_lists(
                self.allocation.allocations,
                self.bus_manager.buses
            )


# Hardcoded sample passenger data (Bengaluru pickup areas)

passengers = [

    Passenger("101", "Aarav", "JP Nagar"),
    Passenger("102", "Anu", "Jayanagar"),
    Passenger("103", "Ravi", "Banashankari"),
    Passenger("104", "Diya", "Rajajinagar"),
    Passenger("105", "Arjun", "JP Nagar"),
    Passenger("106", "Meera", "Jayanagar"),
    Passenger("107", "Adi", "Banashankari"),
    Passenger("108", "Sana", "Rajajinagar"),
    Passenger("109", "Vikram", "JP Nagar"),
    Passenger("110", "Isha", "Jayanagar"),
    Passenger("111", "Kiran", "Banashankari"),
    Passenger("112", "Priya", "Rajajinagar"),
    Passenger("113", "Rahul", "JP Nagar"),
    Passenger("114", "Nisha", "Jayanagar"),
    Passenger("115", "Sid", "Banashankari"),
    Passenger("116", "Kavya", "Rajajinagar"),
    Passenger("117", "Manu", "JP Nagar"),
    Passenger("118", "Aisha", "Jayanagar"),
    Passenger("119", "Dev", "Banashankari"),
    Passenger("120", "Pooja", "Rajajinagar"),
    Passenger("121", "Neil", "JP Nagar"),
    Passenger("122", "Tanvi", "Jayanagar"),
    Passenger("123", "Hari", "Banashankari"),
    Passenger("124", "Riya", "Rajajinagar"),
    Passenger("125", "Akash", "JP Nagar"),
    Passenger("126", "Sneha", "Jayanagar"),
    Passenger("127", "Varun", "Banashankari"),
    Passenger("128", "Maya", "Rajajinagar"),
    Passenger("129", "Kabir", "JP Nagar"),
    Passenger("130", "Sana", "Jayanagar"),
    Passenger("131", "Nikhil", "Banashankari"),
    Passenger("132", "Lavi", "Rajajinagar"),
    Passenger("133", "Om", "JP Nagar"),
    Passenger("134", "Tara", "Jayanagar"),
    Passenger("135", "Yash", "Banashankari")

]


# Hardcoded sample bus data

buses = [

    Bus("KA01AB1234", 10),
    Bus("KA01CD5678", 10),
    Bus("KA01EF9012", 8),
    Bus("KA02CD3344", 9)

]


# Create TransportPlanner object

planner = TransportPlanner(passengers, buses)


# Main menu

while True:

    print("\n===== COLLEGE TRIP TRANSPORT PLANNER =====")

    print("1. Add Passenger")
    print("2. View Passengers")
    print("3. Add Bus")
    print("4. View Buses")
    print("5. Group Passengers by Pickup Point")
    print("6. Allocate Passengers to Buses")
    print("7. Generate Passenger Lists")
    print("8. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        planner.add_passenger()

    elif choice == "2":
        planner.view_passengers()

    elif choice == "3":
        planner.add_bus()

    elif choice == "4":
        planner.view_buses()

    elif choice == "5":
        planner.group_passengers()

    elif choice == "6":
        planner.allocate_passengers()

    elif choice == "7":
        planner.generate_passenger_lists()

    elif choice == "8":
        print("Thank you for using the planner!")
        break

    else:
        print("Invalid choice! Try again.")
