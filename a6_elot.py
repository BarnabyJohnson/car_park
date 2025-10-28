#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CarPark Project
Coursework for: 5020B Programming for non-specialists


@author: 100339785
@date:   17/03/2024

"""

from a2_spot import Spot # importing the Spot class from the a2_spot module
from a3_ev import EV # importing the EV class from the a3_ev module
from a4_card import Card # importing the Card class from the a4_card module
from a5_station import Station # importing the Station class from the a5_station module

# defining the ELot class which is a subclass of Spot
class ELot(Spot):
    
    # initializer to set up the ELot with a specific charging station
    def __init__(self, station):
        super().__init__() # initialize the base class (Spot)
        self.station = station # assign the provided charging station to the ELot
        self.status = "Available" # set the initial status to "Available"
    
    def __str__(self):
        return f"{super().__str__()}, station={self.station}"
    
    # method to update the status of the ELot
    def update(self, new_status):
        self.status = new_status
    
    # method to handle the charging of an electric vehicle (EV)
    def charging(self, card, ev, max_duration, desired_soc):
        if ev.volt < self.station.voltRange[0] or ev.volt > self.station.voltRange[1]:
            return False
        
        # calculate required energy and duration for desired SoC
        energy_needed = (desired_soc - ev.soc) * ev.capacity / 100
        actual_duration = min(max_duration, (energy_needed / self.station.rating) * 60)
        
        # calculate the total cost
        amount_of_energy = (self.station.rating * actual_duration) / 60
        total_cost = Station.basicCost + amount_of_energy * self.station.unitCost
        
        # check if the card has enough credit
        if card.credit < total_cost:
            return False
        
        # perform charging
        card.credit -= total_cost
        ev.charging(amount_of_energy)
        self.update("Occupied")
        
        return True
    
    # method to handle the parking of a car in the ELot
    def parking(self, car, duration):
        if self.status == "Available":
            self.status = "Occupied" # update status to occupied
            self.durations.append(duration) # record duration in spot
            return True
        else:
            return False

# test function to create and test ELot, Station, Card, and EV objects
def tester():
    # create a Station object
    station1 = Station(unitCost=0.5, rating=22, voltRange=(200, 450))
    
    # create an ELot object
    elot1 = ELot(station1)
    
    # create a Card object with initial credit
    card1 = Card(100)
    
    # create an EV object
    ev1 = EV("Rimac Nevera", "Cobalt", "CM43FPW", 75, 240, 50)
    
    # printing initial ELot status
    print("Initial ELot status:", elot1)
    
    # park the car
    if elot1.parking(ev1, 60):
        print("Car parked successfully.")
    else:
        print("Parking failed.")
    
    # printing ELot status after parking
    print("ELot status after parking:", elot1)
    
    # attempt to charge the EV
    if elot1.charging(card1, ev1, 120, 80):
        print("Charging successful.")
    else:
        print("Charging failed.")
    
    # printing final ELot, Card, and EV status
    print("Final ELot status:", elot1)
    print("Card status:", card1)
    print("EV status:", ev1)

# only run the tester function if this script is executed, not when imported
if __name__ == "__main__":
    tester()
