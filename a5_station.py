#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CarPark Project
Coursework for: 5020B Programming for non-specialists


@author: 100339785
@date:   17/03/2024

"""

class Station:
    basicCost = 1  # default value in pounds
    
    def __init__(self, unitCost, rating, voltRange):
        self.unitCost = unitCost
        self.rating = rating
        self.voltRange = voltRange
    
    def __str__(self):
        return (f"Station(unitCost={self.unitCost}, rating={self.rating} kW, "
                f"voltRange={self.voltRange})")
    
    def session(self, minutes):
        # calculate the amount of energy transferred (kWh)
        hours = minutes / 60
        amount = self.rating * hours
        # calculate the total cost of the session
        totalCost = self.basicCost + (amount * self.unitCost)
        return (totalCost, amount)

def tester():
    # creating a Station object
    station1 = Station(unitCost=0.5, rating=22, voltRange=(200, 450))
    
    # printing Station details
    print("Station details:", station1)
    
    # testing the session method
    minutes = 120  # 2 hours
    totalCost, amount = station1.session(minutes)
    print(f"For a session of {minutes} minutes, total cost is £{totalCost:.2f} and energy transferred is {amount:.2f} kWh")

# only run the tester function if this script is executed, not when imported
if __name__ == "__main__":
    tester()
