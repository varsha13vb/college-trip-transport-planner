
class Bus:

    def __init__(self, bus_no, capacity):
        self.bus_no = bus_no
        self.capacity = capacity


class BusManager:

    def __init__(self, buses=None):
        self.buses = buses if buses is not None else []

    def add_bus(self):

        bus_no = input("Enter Bus Number: ").strip()

        if not bus_no:
            print("Bus Number is required!")
            return

        # Check for duplicate Bus Number
        for bus in self.buses:
            if bus.bus_no == bus_no:
                print("Bus Number already exists!")
                return

        capacity_input = input("Enter Seating Capacity: ")

        if not capacity_input.isdigit() or int(capacity_input) <= 0:
            print("Please enter a valid seating capacity!")
            return

        capacity = int(capacity_input)

        bus = Bus(bus_no, capacity)

        self.buses.append(bus)

        print("Bus added successfully!")

    def view_buses(self):

        if not self.buses:
            print("No buses registered.")
            return

        print("\n===== BUS DETAILS =====")

        for bus in self.buses:
            print(
                "Bus:", bus.bus_no,
                "| Capacity:", bus.capacity
            )
