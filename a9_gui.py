#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CarPark Project
Coursework for: 5020B Programming for non-specialists


@author: 100339785
@date:   5/05/2024

This GUI displays information about the car park cmPark. 
It includes the following functionalities:
1. Display a welcome message with the name of the car park and the total number of parking spaces.
2. Provide check buttons to filter parking spaces by type (stall and eLot).
3. Display IDs and status of selected parking spaces.
4. Reset the status of all parking spaces.
5. Clear durations for all eLots.
6. Display the total occupied duration of all parking spaces.
"""

import tkinter as tk
from tkinter import messagebox
from a2_spot import Spot  # Importing the Spot class from the a2_spot module
from a6_elot import ELot  # Importing the ELot class from the a6_elot module
from a8_simulator import cmPark  # Importing the cmPark instance from the a8_simulator module

def update_display():
    selected_types = [] # get the selected types from the check buttons
    if var_stall.get():
        selected_types.append('stall')
    if var_elot.get():
        selected_types.append('eLot')
    
    # if no types are selected, display a message
    if not selected_types:
        text_display.delete('1.0', tk.END)
        text_display.insert(tk.END, "No spaces are selected!")
        return
    
    # display IDs and status of selected parking spaces
    display_text = ""
    for space_id, space in cmPark.parking_spaces.items():
        if isinstance(space, Spot) and 'stall' in selected_types:
            display_text += f"ID: {space_id}, Type: stall, Status: {space.status}\n"
        elif isinstance(space, ELot) and 'eLot' in selected_types:
            display_text += f"ID: {space_id}, Type: eLot, Status: {space.status}\n"
    
    text_display.delete('1.0', tk.END)
    text_display.insert(tk.END, display_text)

# reset the status of all parking spaces
def reset_status():
    for space in cmPark.parking_spaces.values():
        space.reset()
    update_display()
    messagebox.showinfo("Reset Status", "All parking spaces have been reset to 'Available'.")

# clear durations for all eLots
def clear_durations():
    for space in cmPark.parking_spaces.values():
        if isinstance(space, ELot):
            space.clear()
    update_display()
    messagebox.showinfo("Clear Durations", "All eLot durations have been cleared.")

# display the total occupied duration of all parking spaces
def display_total_duration():
    total_duration = 0
    for space in cmPark.parking_spaces.values():
        if isinstance(space, Spot) or isinstance(space, ELot):
            total_duration += sum(space.durations)
    messagebox.showinfo("Total Duration", f"Total occupied duration: {total_duration} minutes")

# create the main window
root = tk.Tk()
root.title("Car Park Information")

# welcome and info messages
welcome_label = tk.Label(root, text=f"Welcome to {cmPark.name}", font=("Helvetica", 16))
welcome_label.pack(pady=10)

info_label = tk.Label(root, text=f"There are {len(cmPark.parking_spaces)} spots in the car park.", font=("Helvetica", 14))
info_label.pack(pady=10)

# check buttons for filtering parking spaces
var_stall = tk.BooleanVar()
var_elot = tk.BooleanVar()

check_stall = tk.Checkbutton(root, text="Stall", variable=var_stall, command=update_display)
check_elot = tk.Checkbutton(root, text="eLot", variable=var_elot, command=update_display)

check_stall.pack()
check_elot.pack()

# text widget to display parking space details
text_display = tk.Text(root, height=10, width=50)
text_display.pack(pady=10)

# buttons for additional functionalities
reset_button = tk.Button(root, text="Reset Status", command=reset_status)
clear_button = tk.Button(root, text="Clear Durations", command=clear_durations)
duration_button = tk.Button(root, text="Show Total Duration", command=display_total_duration)

reset_button.pack(pady=5)
clear_button.pack(pady=5)
duration_button.pack(pady=5)

# start the GUI event loop
root.mainloop()
