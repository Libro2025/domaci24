class Car:
    allowed_brands = ['Opel', 'Suzuki', 'BMW']

    allowed_models = {
        'Opel': {"Opel Corsa", "Opel Astra", "Opel Mokka"},
        'Suzuki': {"Swift", "Vitara"},
        'BMW': {"M3", "GLK"}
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
