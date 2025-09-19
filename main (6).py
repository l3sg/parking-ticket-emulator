# ParkedCar.py
class ParkedCar:
    """
    Simulates a parked car.
    Public attrs: make, model, color, license_number
    Private attr: _minutes_parked  (validated via property)
    """
    def __init__(self, make: str, model: str, color: str, license_number: str, minutes_parked: int = 60):
        self.make = make
        self.model = model
        self.color = color
        self.license_number = license_number
        self.minutes_parked = minutes_parked  # uses setter for validation

    @property
    def minutes_parked(self) -> int:
        return self._minutes_parked

    @minutes_parked.setter
    def minutes_parked(self, value: int) -> None:
        if not isinstance(value, int):
            raise TypeError("minutes_parked must be an integer.")
        if value <= 0:
            raise ValueError("minutes_parked must be a positive integer.")
        self._minutes_parked = value

    def __str__(self) -> str:
        return f"{self.color} {self.make} {self.model} (Plate: {self.license_number}) — Parked {self.minutes_parked} min"
# ParkingMeter.py
class ParkingMeter:
    """
    Simulates a parking meter.
    Private attr: _minutes_purchased (validated via property)
    """
    def __init__(self, minutes_purchased: int = 60):
        self.minutes_purchased = minutes_purchased  # uses setter for validation

    @property
    def minutes_purchased(self) -> int:
        return self._minutes_purchased

    @minutes_purchased.setter
    def minutes_purchased(self, value: int) -> None:
        if not isinstance(value, int):
            raise TypeError("minutes_purchased must be an integer.")
        if value <= 0:
            raise ValueError("minutes_purchased must be a positive integer.")
        self._minutes_purchased = value

    def __str__(self) -> str:
        return f"Meter: {self.minutes_purchased} minutes purchased"
# ParkingTicket.py
import math

class ParkingTicket:
    """
    Simulates a parking ticket.
    """
    def __init__(self, car, officer, illegal_minutes: int):
        self.car = car
        self.officer_name = officer.name
        self.badge_number = officer.badge_number
        self.illegalMinutes = int(illegal_minutes)
        self.fine = self.calculate_fine()

    def calculate_fine(self) -> float:
        # $25 for the first hour or part, plus $10 for each additional hour or part
        hours = math.ceil(self.illegalMinutes / 60)
        if hours <= 0:
            return 0.0
        return 25.0 + max(0, hours - 1) * 10.0

    def __str__(self) -> str:
        return (
            "=== PARKING TICKET ===\n"
            f"Car: {self.car.color} {self.car.make} {self.car.model} (Plate: {self.car.license_number})\n"
            f"Illegal minutes: {self.illegalMinutes}\n"
            f"Fine: ${self.fine:.2f}\n"
            f"Issued by: Officer {self.officer_name}, Badge {self.badge_number}\n"
        )
# PoliceOfficer.py
from typing import Optional

class PoliceOfficer:
    """
    Simulates a police officer inspecting cars.
    """
    def __init__(self, name: str, badge_number: str):
        self.name = name
        self.badge_number = badge_number

    def inspect_car(self, parked_car, parking_meter) -> Optional[ParkingTicket]:
        """
        If the car is over the purchased time, issue and return a ParkingTicket; otherwise return None.
        """
        overtime = parked_car.minutes_parked - parking_meter.minutes_purchased
        if overtime > 0:
            return ParkingTicket(parked_car, self, overtime)
        return None

    def __str__(self) -> str:
        return f"Officer {self.name} (Badge {self.badge_number})"
# main.py

def run_inspection(car, meter, officer):
    ticket = officer.inspect_car(car, meter)
    if ticket:
        print(ticket)
        return True, ticket.fine, officer.name, officer.badge_number
    else:
        print(f"No ticket: {car} is legally parked.\n")
        return False, 0.0, "N/A", "N/A"

def scenario_1():
    print("Scenario 1: A Car Is Parked Legally")
    car = ParkedCar("Toyota", "Camry", "Red", "XYZ123", minutes_parked=30)
    meter = ParkingMeter(minutes_purchased=40)
    officer = PoliceOfficer("John Doe", "5678")
    ticketed, fine, officer_name, badge = run_inspection(car, meter, officer)
    return ("Toyota Camry, Red, XYZ123", car.minutes_parked, meter.minutes_purchased, ticketed, fine, officer_name, badge)

def scenario_2():
    print("Scenario 2: A Car Is Parked Illegally (Less Than an Hour Over Time)")
    car = ParkedCar("Honda", "Accord", "Blue", "ABC987", minutes_parked=70)
    meter = ParkingMeter(minutes_purchased=60)
    officer = PoliceOfficer("Jane Smith", "1234")
    ticketed, fine, officer_name, badge = run_inspection(car, meter, officer)
    return ("Honda Accord, Blue, ABC987", car.minutes_parked, meter.minutes_purchased, ticketed, fine, officer_name, badge)

def scenario_3():
    print("Scenario 3: A Car Is Parked Illegally (Multiple Hours Over Time)")
    car = ParkedCar("Ford", "Mustang", "Black", "LMN456", minutes_parked=190)
    meter = ParkingMeter(minutes_purchased=60)
    officer = PoliceOfficer("James Brown", "4321")
    ticketed, fine, officer_name, badge = run_inspection(car, meter, officer)
    return ("Ford Mustang, Black, LMN456", car.minutes_parked, meter.minutes_purchased, ticketed, fine, officer_name, badge)

def scenario_4():
    print("Scenario 4: Multiple Cars in a Parking Lot")
    officer = PoliceOfficer("Sarah Green", "9999")
    test_data = [
        ("Nissan", "Altima", "White", "JKL321", 60, 60),   # legal
        ("Chevy", "Malibu", "Silver", "QWE789", 80, 60),   # just over
        ("BMW", "X5", "Black", "BMW999", 500, 60),         # well over
        ("Mazda", "3", "Blue", "MAZ321", 45, 60),          # legal
    ]
    rows = []
    for make, model, color, plate, parked, purchased in test_data:
        car = ParkedCar(make, model, color, plate, minutes_parked=parked)
        meter = ParkingMeter(minutes_purchased=purchased)
        ticketed, fine, officer_name, badge = run_inspection(car, meter, officer)
        desc = f"{make} {model}, {color}, {plate}"
        rows.append((desc, parked, purchased, ticketed, fine, officer_name if ticketed else "N/A", badge if ticketed else "N/A"))
    return rows

def print_summary(rows):
    print("Test Data and Results Summary")
    print(f"{'Scenario':<10} {'Car':<35} {'car':<5} {'meter':<5} {'Ticket?':<8} {'Fine':<8} {'Officer':<20}")
    idx = 1
    for row in rows:
        car_desc, car_min, meter_min, ticketed, fine, officer, badge = row
        scenario = f"Scenario {idx}"
        officer_display = f"{officer}, {badge}" if officer != 'N/A' else "N/A"
        print(f"{scenario:<10} {car_desc:<35} {car_min:<5} {meter_min:<5} {('Yes' if ticketed else 'No'):<8} ${fine:>6.2f} {officer_display}")
        idx += 1

if __name__ == "__main__":
    summary_rows = []
    summary_rows.append(scenario_1())
    summary_rows.append(scenario_2())
    summary_rows.append(scenario_3())
    for row in scenario_4():
        summary_rows.append(row)
    print()
    print_summary(summary_rows)

