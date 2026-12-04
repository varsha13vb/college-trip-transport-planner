
class Passenger:

    def __init__(self, student_id, name, pickup):
        self.student_id = student_id
        self.name = name
        self.pickup = pickup


class PassengerManager:

    def __init__(self, passengers=None):
        self.passengers = passengers if passengers is not None else []

    def add_passenger(self):

        student_id = input("Enter Student ID: ")
        name = input("Enter Student Name: ")
        pickup = input("Enter Pickup Point: ")

        # Check for duplicate Student ID
        for passenger in self.passengers:
            if passenger.student_id == student_id:
                print("Student ID already exists!")
                return

        # Create a Passenger object
        passenger = Passenger(student_id, name, pickup)

        # Add passenger to the list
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
