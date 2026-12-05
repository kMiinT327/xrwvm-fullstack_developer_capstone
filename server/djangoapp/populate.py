import json
from pathlib import Path
from .models import CarMake, CarModel


def initiate():
    path = Path(__file__).resolve().parent.parent / "database/data/car_records.json"

    with open(path) as file:
        data = json.load(file)

    for car in data["cars"]:
        make, _ = CarMake.objects.get_or_create(
            name=car["make"]
        )

        CarModel.objects.get_or_create(
            car_make=make,
            name=car["model"],
            type=car["bodyType"],
            year=car["year"]
        )

    print("Car Makes:", CarMake.objects.count())
    print("Car Models:", CarModel.objects.count())
