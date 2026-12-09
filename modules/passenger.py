
class Passenger:

    def __init__(self, student_id, name, pickup):
        self.student_id = student_id
        self.name = name
        self.pickup = pickup


class PassengerManager:

    def __init__(self, passengers=None):
        self.passengers = passengers if passengers is not None else []

    def add_passenger(self, pickup_points):

        student_id = input("Enter Student ID: ")
        name = input("Enter Student Name: ")

        # Check for duplicate Student ID
        for passenger in self.passengers:
            if passenger.student_id == student_id:
                print("Student ID already exists!")
                return

        if not pickup_points:
            print("No approved pickup points available!")
            return

        print("\n===== APPROVED PICKUP POINTS =====")

        for index, point in enumerate(pickup_points, start=1):
            print(index, ".", point.location)

        choice = input("Select Pickup Point Number: ")

        if not choice.isdigit():
            print("Invalid pickup point selection!")
            return

        choice = int(choice)

        if choice < 1 or choice > len(pickup_points):
            print("Invalid pickup point selection!")
            return

        pickup = pickup_points[choice - 1].location

        # Create a Passenger object
        passenger = Passenger(student_id, name, pickup)

        self.passengers.append(passenger)

        print("Passenger added successfully!")

    def view_passengers(self):

        if not self.passengers:
            print("No passengers registered.")
            return

        print("\n===== PASSENGER DETAILS =====")

        for passenger in self.passengers:
            print(
                "SRN:", passenger.student_id,
                "| Name:", passenger.name,
                "| Pickup:", passenger.pickup
            )
