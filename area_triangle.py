#!/usr/bin/env python3
# Created By: Emmanuella Taiwo
# created on 2nd december, 2026
# This program calculates the area of a triangle using
# the base and height and it catches errors if the user
# enters a non-numeric value


def calculate_area(base, height):
    # this function calculates the area of a triangle using the base and height
    area = (base * height) / 2
    return area


def main():
    # this function gets the base and height from the user and calls the calculate_area function
    try:
        base = float(input("Enter the base of the triangle: "))
        height = float(input("Enter the height of the triangle: "))
        area = calculate_area(base, height)
        print("The area of the triangle is: {0} cm²".format(area))
    except ValueError:
        print("One or more of the values entered is not a valid number.")


if __name__ == "__main__":
    main()
