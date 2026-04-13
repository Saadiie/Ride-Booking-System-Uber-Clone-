class RideManager:
    drivers = []
    rides = []   # ✅ ADD THIS

    @classmethod
    def add_driver(cls, driver):
        cls.drivers.append(driver)

    @classmethod
    def find_driver(cls):
        for driver in cls.drivers:
            if driver.available:
                driver.available = False
                return driver
        return None

    # ✅ ADD THIS METHOD
    @classmethod
    def add_ride(cls, ride):
        cls.rides.append(ride)

    # ✅ ADD THIS METHOD
    @classmethod
    def show_rides(cls):
        if not cls.rides:
            print("No rides found")
            return

        for ride in cls.rides:
            print(ride)