#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CarPark Project
Coursework for: 5020B Programming for non-specialists


@author: 100339785
@date:   17/03/2024

"""

# importing the Car class from the a1_car module
from a1_car import Car

# defining the Spot class to represent a parking spot
class Spot:
    
    # initializer to set the status to 'Available' and initialize the durations list as empty
    def __init__(self):
        self.status = "Available"
        self.durations = []
    
    def __str__(self):
        return f"Spot(status={self.status}, durations={self.durations})"
    
    # method to park the car if a spot is available
    def parking(self, car, duration):
        if self.status == "Available":
            self.status = "Occupied"
            self.durations.append(duration)
            return True
        else:
            return False
    
    # method to reset the satus of spot to available
    def reset(self):
        self.status = "Available"
    
    # method to clear the satus of the spot and clear the durations
    def clear(self):
        self.status = "Available"
        self.durations = []
    
# test function to create and display spot and car objects
def tester():
    
    # creating a Car object
    car1 = Car("Mclaren P1", "Orange", "RK79HJE")
    car2 = Car("Rimac Nevera", "Cobalt", "CM43FPW")
    
    # creating a Spot object
    spot1 = Spot()
    spot2 = Spot()
    
    # printing initial status of the Spot
    print(spot1)
    print(spot2)
    
    # parking the car
    if spot1.parking(car1, 120):
        print("Car parked.")
    else:
        print("Parking not available.")
    
    # printing status after parking
    print(spot1)
    
    # resetting the spot
    spot1.reset()
    print("Spot after reset:", spot1)
    
    # clearing the spot
    spot1.clear()
    print("Spot after clear:", spot1)
    
    if spot2.parking(car2, 60):
        print("Car parked. ")
    else:
            print("Parking not available")
            
    print(spot2)
        
        # resetting the spot
    spot2.reset()
    print("Spot after reset:", spot2)
        
        # clearing the spot
    spot2.clear()
    print("Spot after clear:", spot2)

# only run the tester function if this script is executed, not when imported
if __name__ == "__main__":
    tester()

