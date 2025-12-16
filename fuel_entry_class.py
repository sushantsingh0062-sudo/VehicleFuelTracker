class FuelEntry:
    def __init__(self, date, liters, odometer, price_per_liter):
        self.date = date
        self.liters = float(liters)
        self.odometer = float(odometer)
        self.price_per_liter = float(price_per_liter)

        self.total_cost = round(self.liters * self.price_per_liter, 2)
        self.mileage = None
