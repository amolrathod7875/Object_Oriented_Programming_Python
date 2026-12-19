# Vehicle Rental Pricing Engine

## Overview

Day 04 challenge: a vehicle rental pricing engine demonstrating **inheritance**, **method overriding**, and **polymorphism**. `vehicle` is the base class with `id` and `daily_rate`; `Car`, `Bike`, and `Truck` each override `rental_cost(days)` with a type-specific fee rule. `RentalService` accepts a mixed list of vehicles and prints a quotation for each through the same `rental_cost(days)` call.

## Tasks

- [x] Create a `Vehicle` base class with `id` and `daily_rate`; derive `Car`, `Bike` and `Truck`.
- [x] Each subclass implements `rental_cost(days)` with a type-specific fee rule you document.
- [x] Build a `RentalService` that accepts a mixed `Vehicle` list and prints quotations.

## Pass Checks

- [x] Every vehicle computes cost through the same `rental_cost(days)` call.
- [x] `days=0` and a negative rate are rejected.
- [x] At least two subclasses produce different prices for the same rate and duration.

## Code

```python
class vehicle:
    def __init__(self, id, daily_rate):
        if daily_rate < 0:
            raise ValueError("Rate cannot be negative")
        self.id = id
        self.daily_rate = daily_rate

    def rental_cost(self, days):
        if days <= 0:
            raise ValueError("Days must be greater then 0")
        return self.daily_rate * days

class Car(vehicle):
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
```

## How the Code Satisfies the Tasks

- **Inheritance**: `Car`, `Bike`, and `Truck` inherit from `vehicle` and reuse the base `daily_rate` and validation logic.
- **Method overriding**: each subclass overrides `rental_cost` and calls `super().rental_cost(days)` first, so the base cost is always computed; then applies its type-specific adjustment.
- **Polymorphism**: `RentalService.print_quotations` calls `vehicle.rental_cost(days)` on each object without knowing its concrete type, so any `vehicle` subclass is handled uniformly.
- **Validation**: negative `daily_rate` and nonpositive `days` raise `ValueError` before any cost is computed.

## Sample Behavior

```python
vehicles = [
    Car("C101", 1000),
    Bike("B101", 1000),
    Truck("T101", 1000)
]

service = RentalService(vehicles)
service.print_quotations(3)
```

Expected output:

```
Car C101: Rs. 3500.00
Bike B101: Rs. 2700.00
Truck T101: Rs. 3600.00
```

With `daily_rate=1000` and `days=3`: base cost is 3000; Car adds 500 (3500), Bike multiplies by 0.90 (2700), Truck by 1.20 (3600).

## Running the example

```bash
cd "Exercise/Vehicle Rental Pricing Engine"
python code.py
```

## Interview Questions

1. **How does method overriding differ from overloading in Python?**
   Overriding replaces the implementation of an existing method in a subclass (same signature, called through the subclass instance), while overloading adds multiple methods with the same name but different parameters in the same class. Python has no dedicated overloading syntax; the same name with different arities may still work if the signatures are distinguishable.

2. **Why is calling `super().rental_cost(days)` before applying the subclass adjustment important?**
   It guarantees the base-class cost is always computed from the validated `daily_rate` and `days`, so the subclass only modifies the base result.

3. **Why does `RentalService` work unchanged for any `vehicle` subclass?**
   Because it only depends on the polymorphic interface `rental_cost(days)`; each subclass contributes its own fee rule through overriding.

4. **What invariants are enforced and where?**
   `daily_rate >= 0` in `vehicle.__init__` and `days > 0` in `rental_cost`. Both raise `ValueError`, so no negative or zero duration can produce a cost.

5. **What are the time and space complexities?**
   Each quotation is computed in O(1) per vehicle (a few multiplications), and the service is O(n) in the number of vehicles for n quotations.
