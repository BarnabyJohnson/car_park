#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CarPark Project
Coursework for: 5020B Programming for non-specialists


@author: 100339785
@date:   20/04/2024

"""

import random
import matplotlib.pyplot as plt
from a2_spot import Spot  # importing the Spot class from the a2_spot module
from a5_station import Station  # importing the Station class from the a5_station module
from a6_elot import ELot  # importing the ELot class from the a6_elot module
from a7_park import Park  # importing the Park class from the a7_park module


# three distinct charging Station instances
station1 = Station(unitCost=0.4, rating=20, voltRange=(200, 400))
station2 = Station(unitCost=0.5, rating=25, voltRange=(220, 450))
station3 = Station(unitCost=0.6, rating=30, voltRange=(250, 500))

# six Spot instances representing six parking stalls
spots = [Spot() for _ in range(6)]

# three ELot instances, each with one distinct charging Station instance
elot1 = ELot(station1)
elot2 = ELot(station2)
elot3 = ELot(station3)

# creating a Park instance called cmPark and add all parking spaces
cmPark = Park("cmPark")
cmPark.add([elot1, elot2, elot3] + spots)

# outputs information about cmPark to a file named "cmPark.txt"
cmPark.toFile("cmPark.txt")

# simulates parking events for each eLot
for elot in [elot1, elot2, elot3]:
    for _ in range(3):
        duration = random.randint(10, 120)
        elot.parking("Dummy Car", duration)

# plots a bar chart for the total occupied durations of the eLots
elots = [elot1, elot2, elot3]
labels = [f"ELot {i}" for i in range(1, 4)]
occupied_durations = [sum(elot.durations) for elot in elots]

plt.bar(labels, occupied_durations)
plt.xlabel('ELot')
plt.ylabel('Total Occupied Duration (minutes)')
plt.title('Total Occupied Durations of ELots')
plt.savefig('zfig.pdf', format='pdf') # saves as a pdf
plt.show()
