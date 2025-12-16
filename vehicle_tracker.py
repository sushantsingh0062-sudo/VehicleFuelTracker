import csv
import os
from collections import defaultdict
import matplotlib.pyplot as plt
from fuel_entry_class import FuelEntry


class VehicleTracker:
    def __init__(self, vehicle_name):
        self.vehicle_name = vehicle_name
        self.file_path = f"data/{vehicle_name}.csv"
        self.entries = []
        self.load_data()

    def load_data(self):
        if os.path.exists(self.file_path):
            with open(self.file_path, "r") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    entry = FuelEntry(
                        row["date"],
                        row["liters"],
                        row["odometer"],
                        row["price"]
                    )
                    entry.total_cost = float(row["total_cost"])
                    self.entries.append(entry)

            self.calculate_mileage()

    def save_entry(self, entry):
        os.makedirs("data", exist_ok=True)

        file_exists = os.path.exists(self.file_path)
        with open(self.file_path, "a", newline="") as f:
            writer = csv.writer(f)

            if not file_exists:
                writer.writerow(
                    ["date", "liters", "odometer", "price", "total_cost"]
                )

            writer.writerow([
                entry.date,
                entry.liters,
                entry.odometer,
                entry.price_per_liter,
                entry.total_cost
            ])

    def add_entry(self, date, liters, odometer, price):
        entry = FuelEntry(date, liters, odometer, price)
        self.entries.append(entry)
        self.calculate_mileage()
        self.save_entry(entry)

    def calculate_mileage(self):
        for i in range(1, len(self.entries)):
            distance = self.entries[i].odometer - self.entries[i - 1].odometer
            if distance > 0:
                self.entries[i].mileage = round(
                    distance / self.entries[i].liters, 2
                )

    def average_mileage(self):
        values = [e.mileage for e in self.entries if e.mileage]
        if not values:
            return None
        return round(sum(values) / len(values), 2)

    # ALERT
    def mileage_alert(self, threshold=0.2):
        if len(self.entries) < 2:
            return None

        avg = self.average_mileage()
        latest = self.entries[-1].mileage

        if avg and latest and latest < avg * (1 - threshold):
            return f"ALERT: Mileage dropped to {latest} km/l (Avg {avg})"

        return None

    # Mileage Graph
    def mileage_graph(self):
        mileages = [e.mileage for e in self.entries if e.mileage]
        if not mileages:
            return

        os.makedirs("graphs", exist_ok=True)

        plt.plot(mileages, marker="o")
        plt.title("Mileage Trend")
        plt.xlabel("Entry")
        plt.ylabel("Mileage (km/l)")
        plt.grid()
        plt.savefig(f"graphs/{self.vehicle_name}_mileage.png")
        plt.close()


    # Monthly Expense Graph
    def monthly_expense_graph(self):
        monthly = defaultdict(float)

        for e in self.entries:
            month = e.date[:7]  
            monthly[month] += e.total_cost

        if not monthly:
            return

        os.makedirs("graphs", exist_ok=True)

        plt.bar(monthly.keys(), monthly.values())
        plt.title("Monthly Fuel Expense")
        plt.xlabel("Month")
        plt.ylabel("Expense")
        plt.savefig(f"graphs/{self.vehicle_name}_monthly_expense.png")
        plt.close()

