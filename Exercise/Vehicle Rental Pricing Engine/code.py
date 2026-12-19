class vehicle :
    def __init__(self, id, daily_rate):
        if daily_rate < 0 :
            raise ValueError("Rate cannot be negative")

        self.id = id 
        self.daily_rate = daily_rate
    def rental_cost(self,days):
        if days <= 0 :
            raise ValueError("Days must be greater then 0")
        return self.daily_rate * days

class Car(vehicle) :
    def rental_cost(self, days):
        return super().rental_cost(days) + 500

class Bike(vehicle):
    def rental_cost(self, days):
        return super().rental_cost(days) * 0.90

class Truck(vehicle):
    def rental_cost(self, days):
        return super().rental_cost(days) * 1.20  

class RentalService:
    def __init__(self, vehicles):
        self.vehicles = vehicles

    def print_quotations(self, days):
        for vehicle in self.vehicles:
            cost = vehicle.rental_cost(days)
            print(f"{type(vehicle).__name__} "
                  f"{vehicle.id}: Rs. {cost:.2f}")

vehicles = [
    Car("C101", 1000),
    Bike("B101", 1000),
    Truck("T101", 1000)
]

service = RentalService(vehicles)
service.print_quotations(3)