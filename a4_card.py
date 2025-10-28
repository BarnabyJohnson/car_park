#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CarPark Project
Coursework for: 5020B Programming for non-specialists


@author: 100339785
@date:   19/03/2024

"""

# defining the Card class to represent a prepaid payment card for a car park
class Card:
    
    # class variable to keep track of the number of cards issued
    numCards = 0
    
    # initializer to set up the initial credit for the card and update the card count
    def __init__(self, initial_credit):
        if initial_credit < 0: 
            raise ValueError("Initial credit must be a non-negative number.") # ensure the credit is non-negative
        self._credit = initial_credit
        Card.numCards += 1
    
    # string representation method to return a readable string of the card's details
    def __str__(self):
        return f"Card(numCards={self.numCards}, credit={self._credit})"
    
    # getter for the credit property
    @property
    def credit(self):
        return self._credit
    
    # setter for the credit property, ensures the credit is non-negative
    @credit.setter
    def credit(self, value):
        if value < 0:
            raise ValueError("Credit must be a non-negative number.")
        self._credit = value
    
    # method to top up the card with a positive amount
    def topup(self, amount):
        if amount <= 0:
            raise ValueError("Top-up amount must be a positive number.")
        self._credit += amount
    
    # method to pay from the cards credit
    def pay(self, amount):
        if amount <= 0:
            raise ValueError("Payment amount must be a positive number.")
        if self._credit >= amount:
            self._credit -= amount
            return True
        else:
            return False # check if there is enough credit for transaction

# test function to create and display a Card object, simulate topping up, and making a payment
def tester():
    # creating a Card object
    card1 = Card(50)
    
    # printing Card details before top-up
    print("Before top-up:", card1)
    
    # topping up the card
    card1.topup(30)
    
    # printing Card details after top-up
    print("After top-up:", card1)
    
    # making a payment
    amount_to_pay = 40
    if card1.pay(amount_to_pay):
        print(f"Payment of £{amount_to_pay} successful.")
    else:
        print("Insufficient funds to make payment.")

# only run the tester function if this script is executed, not when imported
if __name__ == "__main__":
    tester()

