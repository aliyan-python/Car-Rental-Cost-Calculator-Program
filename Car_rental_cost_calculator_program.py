# Car Rental Cost Calculator
# Objective: Calculate total car rental cost based on car type and number of days.

def get_car_type():
    print("Car Types")
    print("1. Economy - 5000 Per Day")
    print("2. Standard - 10000 Per Day")
    print("3. Luxury - 30000 Per Day")
    choice = int(input("Enter Car Type(1-3):"))
    return choice


def get_rental_days():
    days = int(input("Enter Rental Days:"))
    return days


def calculate_cost(choice, days):
    if choice == 1:
        rate = 5000
    elif choice == 2:
        rate = 10000
    elif choice == 3:
        rate = 30000

    total_cost = rate * days
    return total_cost


def show_result(total_cost):
    if total_cost > 0:
        print("Total Rental Cost:", total_cost)


def main():
    choice = get_car_type()
    days = get_rental_days()
    total_cost = calculate_cost(choice, days)
    show_result(total_cost)


main()
