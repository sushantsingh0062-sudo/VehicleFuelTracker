from vehicle_tracker import VehicleTracker

print("Vehicle Fuel Consumption Tracker")

vehicle = input("Enter vehicle name/number: ")
tracker = VehicleTracker(vehicle)

while True:
    print("\n1. Add Fuel Entry")
    print("2. Show Average Mileage")
    print("3. Check Alert")
    print("4. Generate Mileage Graph")
    print("5. Generate Monthly Expense Graph")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        date = input("Date (YYYY-MM-DD): ")
        liters = input("Liters filled: ")
        odometer = input("Odometer reading: ")
        price = input("Price per liter: ")

        tracker.add_entry(date, liters, odometer, price)

        alert = tracker.mileage_alert()
        if alert:
            print(alert)

    elif choice == "2":
        avg = tracker.average_mileage()
        if avg:
            print("Average Mileage:", avg, "km/l")
        else:
            print("Not enough data")

    elif choice == "3":
        alert = tracker.mileage_alert()
        if alert:
            print(alert)
        else:
            print("No alert")

    elif choice == "4":
        tracker.mileage_graph()
        print("Mileage graph saved in graphs folder")

    elif choice == "5":
        tracker.monthly_expense_graph()
        print("Monthly expense graph saved in graphs folder")

    elif choice == "6":
        print("Thank you")
        break

    else:
        print("Invalid choice")
