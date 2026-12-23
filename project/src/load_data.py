

import csv

def load_cars(filepath):
    cars = []
    with open(filepath, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            car = {}
            for key, value in row.items():
                if key == "symboling":
                    car[key] = value
                else:
                    car[key] = float(value)
            cars.append(car)
    return cars
