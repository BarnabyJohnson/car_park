#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CarPark Project
Coursework for: 5020B Programming for non-specialists


@author: 100339785
@date:   17/03/2024

"""
# define the class Car
class Car:
    
    # intializer to set model, color and reg
    def __init__(self, model, color, reg):
        self.model = model
        self.color = color
        self.reg = reg
    
    # string method to return readable string of car details
    def __str__(self):
        return f"Car(model= {self.model}, color= {self.color}, reg= {self.reg})"

# tester function    
def tester():
    
    # creating three car objects
    car1 = Car("Mclaren P1", "Orange", "RK79HJE")
    car2 = Car("Rimac Nevera", "Cobalt", "CM43FPW")
    car3 = Car("Honda Civic Type R", "Black", "SA07SOA")
    
    # sorting the cars into a list
    cars = [car1, car2, car3]
    
    # iterating through the list to print the car objects
    for car in cars:
        print(car)

# only run the tester function if this script is executed, not when imported
if __name__ == "__main__":
    tester()
