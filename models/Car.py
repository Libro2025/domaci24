class Car:
    allowed_brands = ['Opel', 'Suzuki', 'BMW']

    allowed_models = {
        "Opel": [
            {"model": "Opel Corsa", "production_year": 2019, "power": 75,  "rented": False, "rented_until": None},
            {"model": "Opel Astra", "production_year": 2021, "power": 130, "rented": True, "rented_until": None},
            {"model": "Opel Mokka", "production_year": 2017, "power": 140, "rented": True, "rented_until": None}
        ],
        "Suzuki": [
            {"model": "Swift",  "production_year": 2020, "power": 90,  "rented": False, "rented_until": None},
            {"model": "Vitara", "production_year": 2018, "power": 120, "rented": False, "rented_until": None}
        ],
        "BMW": [
            {"model": "BMW M3",  "production_year": 2022, "power": 480, "rented": False, "rented_until": None},
            {"model": "BMW GLK", "production_year": 2014, "power": 170, "rented": False, "rented_until": None}
        ]
    }

    def __init__(self):
        self.__brand = None
        self.__model = None

    @property
    def brand(self):
        return self.__brand

    @brand.setter
    def brand(self, brand):
        if brand not in Car.allowed_brands:
            raise ValueError(f"Brand '{brand}' nije dozvoljen! Dozvoljeni su: {Car.allowed_brands}")

        if self.__model is not None and self.__model not in Car.allowed_models[brand]:
            print(f"Model {self.__model} ne pripada brandu {brand}, model je poništen.")
            self.__model = None

        self.__brand = brand

    @property
    def model(self):
        return self.__model

    @model.setter
    def model(self, model):
        if self.__brand is None:
            raise ValueError("Prvo postavi brand, pa onda model!")

        if model not in Car.allowed_models[self.__brand]:
            print(f"Model {model} nije dozvoljen za {self.__brand}!")
            return

        self.__model = model


car = Car()
car.brand = 'Opel'
car.model = 'Opel Astra'

car.brand = 'BMW'
print(car.brand, car.model)

car.model = 'M3'
print(car.brand, car.model)
