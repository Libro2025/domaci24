class Car:

    def __init__(self):
        self.__brand = None
        self.__model = None

    @staticmethod
    def model_names(brand):
        return [car['model'] for car in Car.allowed_models[brand]]

    @property
    def brand(self):
        return self.__brand

    @brand.setter
    def brand(self, brand):
        if brand not in Car.allowed_models:
            raise ValueError(f"Brand '{brand}' nije dozvoljen! Dozvoljeni su: {list(Car.allowed_models)}")

        if self.__model is not None and self.__model not in Car.model_names(brand):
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

        if model not in Car.model_names(self.__brand):
            raise ValueError(f"Model {model} nije dozvoljen za {self.__brand}! "
                             f"Dozvoljeni su: {Car.model_names(self.__brand)}")

        self.__model = model