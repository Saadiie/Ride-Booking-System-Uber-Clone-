from user import User
from driver import Driver
from vehicle import Vehicle
from ride import EconomyRide, LuxuryRide
from payment import Payment
from manager import RideManager

# Create user
name = input("Enter your name: ")
balance = int(input("Enter your wallet balance: "))

user = User(name, balance)

# Create drivers
v1 = Vehicle("Honda Civic", "ABC123")
v2 = Vehicle("Corolla", "XYZ789")

driver1 = Driver("Ali", v1)
driver2 = Driver("Ahmed", v2)

RideManager.add_driver(driver1)
RideManager.add_driver(driver2)

# 🔥 CLI MENU STARTS HERE
while True:
    print("\n1. Book Ride")
    print("2. View Rides")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        driver = RideManager.find_driver()

        if driver:
            distance = int(input("Enter distance (km): ").replace("km", "").strip())

            ride_type = input("Select ride type (economy/luxury): ")

            if ride_type == "economy":
                ride = EconomyRide(user, driver, distance)
            else:
                ride = LuxuryRide(user, driver, distance)

            fare = ride.calculate_fare()
            print("Fare:", fare)

            # 💳 PAYMENT FIRST (IMPORTANT FIX)
            payment = Payment(user)

            if payment.pay(fare):
                print("Payment successful!")

                ride.start_ride()
                print("Ride started...")

                ride.complete_ride()
                print("Ride completed!")

                RideManager.add_ride(ride)

            else:
                print("Payment failed! Ride cancelled.")
                driver.available = True   # 🔥 IMPORTANT FIX

        else:
            print("No drivers available")

    elif choice == "2":
        RideManager.show_rides()

    elif choice == "3":
        print("Exiting system...")
        break