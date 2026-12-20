class User:

    users = []

    def __init__(self):
        self.__name = None
        self.__age = None

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, new_name):
        split_name = new_name.split()

        if len(split_name) < 2:
            raise ValueError("Add first name and last name (in this order)")

        self.__name = new_name

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, age):
        if age < 18:
            raise ValueError('Person must be 18 year old or older!')

        self.__age = age

    def validate_create_new_user(self):
        if self.__name is None or self.__age is None:
            ValueError('Please set Name or Age of the User')

        User.users.append([self.__name, self.__age])
        return User.users


