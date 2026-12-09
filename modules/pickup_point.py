
class PickupPoint:
    def __init__(self, pickup_id, location):
        self.pickup_id = pickup_id
        self.location = location


class PickupPointManager:
    def __init__(self, pickup_points=None):
        self.pickup_points = pickup_points if pickup_points is not None else []

    def add_pickup_point(self):
        pickup_id = input("Enter Pickup Point ID: ")
        location = input("Enter Pickup Location: ")

        pickup_point = PickupPoint(pickup_id, location)
        self.pickup_points.append(pickup_point)

        print("Pickup point added successfully!")

    def view_pickup_points(self):
        if not self.pickup_points:
            print("No pickup points available.")
            return

        print("\n===== APPROVED PICKUP POINTS =====")

        for point in self.pickup_points:
            print(
                "ID:", point.pickup_id,
                "| Location:", point.location
            )
