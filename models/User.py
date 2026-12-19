class User:

    def get_name(self):
        return self.__name


    def set_name(self, name):
        if len(name) < 5:
            raise ValueError('Character of name must be lees than 4 characters!')

        self.__name = name


    def get_age(self):
        return self.__age


    def set_age(self, age):
        if age < 18:
            raise ValueError('Person must be 18 year old or older!')

        self.__age = age



matija = User()
matija.set_age(19)
print(matija.get_age())




