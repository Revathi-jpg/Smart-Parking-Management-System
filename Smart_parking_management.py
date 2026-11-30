from datetime import datetime
from math import ceil


class Vehicle:
    def __init__(self, number, owner):
        self.number = number.upper().strip()
        self.owner = owner.strip()
        self.entry_time = datetime.now()

    def display_details(self):
        print("Vehicle Number:", self.number)
        print("Owner Name:", self.owner)
        print(
            "Entry Time:",
            self.entry_time.strftime("%d-%m-%Y %I:%M:%S %p")
        )


class Car(Vehicle):
    def get_rate(self):
        return 50


class Bike(Vehicle):
    def get_rate(self):
        return 20


class Truck(Vehicle):
    def get_rate(self):
        return 100

class ParkingSystem:
    def __init__(self):
        self.total_slots = 10

        self.slots = {
            i: None for i in range(1, self.total_slots + 1)
        }

        self.vehicle_types = ("car", "bike", "truck")

        self.vehicle_classes = {
            "car": Car,
            "bike": Bike,
            "truck": Truck
        }

        self.vehicle_numbers = set()

    def display_slots(self):
        print("\n------ PARKING SLOT STATUS ------")

        occupied = [
            slot for slot, vehicle in self.slots.items()
            if vehicle is not None
        ]

        available = [
            slot for slot, vehicle in self.slots.items()
            if vehicle is None
        ]

        print("Total Slots:", self.total_slots)
        print("Occupied:", len(occupied))
        print("Available:", len(available))

        for slot, vehicle in self.slots.items():
            if vehicle is None:
                print("Slot", slot, "- Available")
            else:
                print("Slot", slot, "-", vehicle.number)

    def park_vehicle(self):
        print("\n------ VEHICLE ENTRY ------")

        number = input("Enter vehicle number: ").upper().strip()

        if number == "":
            print("Vehicle number cannot be empty!")
            return

        if number in self.vehicle_numbers:
            print("Vehicle already parked!")
            return

        if len(number) < 5:
            print("Enter a valid vehicle number!")
            return

        vehicle_type = input(
            "Enter type (car/bike/truck): "
        ).lower().strip()

        if vehicle_type not in self.vehicle_types:
            print("Invalid vehicle type!")
            return

        if len(self.vehicle_numbers) >= self.total_slots:
            print("Parking is full!")
            return

        owner = input("Enter owner name: ").strip()

        if not owner:
            print("Owner name cannot be empty!")
            return

        for slot, vehicle in self.slots.items():
            if vehicle is None:
                vehicle_class = self.vehicle_classes[vehicle_type]
                new_vehicle = vehicle_class(number, owner)

                self.slots[slot] = new_vehicle
                self.vehicle_numbers.add(number)

                rate = new_vehicle.get_rate()

                print("\nVehicle parked successfully!")
                print("Allocated Slot:", slot)
                print("Vehicle Number:", number)
                print("Vehicle Type:", vehicle_type.capitalize())

                print("Number Prefix:", number[:2])
                print("Last Four Characters:", number[-4:])
                print("Alternate Characters:", number[::2])

                print(
                    "Entry Time:",
                    new_vehicle.entry_time.strftime(
                        "%d-%m-%Y %I:%M:%S %p"
                    )
                )

                print("Parking Rate Per Hour: Rs.", rate)
                return

    def remove_vehicle(self):
        print("\n------ VEHICLE EXIT ------")

        number = input("Enter vehicle number: ").upper().strip()

        for slot, vehicle in self.slots.items():
            if vehicle is not None and vehicle.number == number:
                exit_time = datetime.now()

                parking_duration = exit_time - vehicle.entry_time
                total_seconds = int(parking_duration.total_seconds())

                hours, remaining_seconds = divmod(total_seconds, 3600)
                minutes, seconds = divmod(remaining_seconds, 60)

                charged_hours = max(1, ceil(total_seconds / 3600))

                rate = vehicle.get_rate()
                amount = charged_hours * rate

                print("\n========== PARKING BILL ==========")

                vehicle.display_details()

                print(
                    "Exit Time:",
                    exit_time.strftime("%d-%m-%Y %I:%M:%S %p")
                )

                print("\n------ PARKING DURATION ------")
                print("Hours:", hours)
                print("Minutes:", minutes)
                print("Seconds:", seconds)

                print(
                    "Total Parking Time:",
                    f"{hours} Hours {minutes} Minutes {seconds} Seconds"
                )

                print("\n------ BILL DETAILS ------")
                print("Vehicle Type:", type(vehicle).__name__)
                print("Charged Hours:", charged_hours)
                print("Rate Per Hour: Rs.", rate)
                print("Total Amount: Rs.", amount)

                print("==================================")

                self.slots[slot] = None
                self.vehicle_numbers.discard(number)

                print("Vehicle exited successfully!")
                return

        print("Vehicle not found!")

    def search_vehicle(self):
        number = input(
            "Enter vehicle number to search: "
        ).upper().strip()

        found = [
            (slot, vehicle)
            for slot, vehicle in self.slots.items()
            if vehicle is not None and vehicle.number == number
        ]

        if found:
            slot, vehicle = found[0]

            print("\nVehicle Found!")
            print("Slot Number:", slot)

            vehicle.display_details()

            print(
                "Parking Rate Per Hour: Rs.",
                vehicle.get_rate()
            )
        else:
            print("Vehicle not found!")

    def display_rates(self):
        print("\n------ PARKING RATES ------")

        for vehicle_type in self.vehicle_types:
            vehicle_class = self.vehicle_classes[vehicle_type]
            rate = vehicle_class("TEMP123", "Demo").get_rate()

            print(
                vehicle_type.capitalize(),
                "- Rs.", rate, "per hour"
            )

    def menu(self):
        while True:
            print("\n================================")
            print("   SMART PARKING MANAGEMENT")
            print("================================")

            print("1. Display Parking Slots")
            print("2. Park Vehicle")
            print("3. Remove Vehicle")
            print("4. Search Vehicle")
            print("5. Display Parking Rates")
            print("6. Exit")

            try:
                choice = int(input("\nEnter your choice: "))

            except ValueError:
                print("Please enter numbers only!")
                continue

            if choice == 1:
                self.display_slots()

            elif choice == 2:
                self.park_vehicle()

            elif choice == 3:
                self.remove_vehicle()

            elif choice == 4:
                self.search_vehicle()

            elif choice == 5:
                self.display_rates()

            elif choice == 6:
                print("Thank you for using Smart Parking!")
                break

            else:
                print("Invalid choice!")


parking = ParkingSystem()
parking.menu()
