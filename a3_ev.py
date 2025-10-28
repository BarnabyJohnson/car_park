#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CarPark Project
Coursework for: 5020B Programming for non-specialists


@author: 100339785
@date:   19/03/2024

"""

# importing the Car class from the a1_car module
from a1_car import Car

# defining the EV class as a subclass of the Car class
class EV(Car):
    
    # intializer to give the class the atributes; model, color, reg, capacity, volt, and soc
    def __init__(self, model, color, reg, capacity, volt, soc):
        
        # call the intializer for the super class Car
        super().__init__(model, color, reg)
        self.capacity = capacity # battery capacity (kWh)
        self.volt = volt # charging volatage (V)
        self.soc = soc # state of charge (%)
    
    def __str__(self):
        return f"{super().__str__()}, capacity={self.capacity} kWh, volt={self.volt}V, soc={self.soc}%"
    
    # method to charge ev
    def charging(self, amount):
        self.soc += (100 * amount) / self.capacity
        self.soc = min(self.soc, 100) # ensure soc does not exceed 100

def tester():
    # creating an EV object
    ev1 = EV("Rimac Nevera", "Cobalt", "CM43FPW", 75, 240, 50)
    
    # printing EV details before charging
    print("Before charging:", ev1)
    
    # charging the EV
    ev1.charging(10)
    
    # printing EV details after charging
    print("After charging:", ev1)

# only run the tester function if this script is executed, not when imported
if __name__ == "__main__":
    tester()
