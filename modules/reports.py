
class Report:

    def generate_passenger_lists(self, allocations, buses):

        for bus in buses:

            bus_no = bus.bus_no
            passengers = allocations.get(bus_no, [])

            print("\n==========================")
            print("BUS:", bus_no)
            print("==========================")

            if not passengers:
                print("No passengers assigned.")

            for i, passenger in enumerate(passengers, start=1):

                print(
                    "Seat:", i,
                    "| SRN:", passenger.student_id,
                    "| Name:", passenger.name,
                    "| Pickup:", passenger.pickup
                )

            occupied = len(passengers)
            available = bus.capacity - occupied

            print("--------------------------")
            print("Occupied Seats:", occupied)
            print("Available Seats:", available)
