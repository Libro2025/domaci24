class User:

    def __init__(self):
        self.__first_name = None
        self.__last_name = None
        self.__age = None

    @property
    def name(self):
        if self.__first_name is None:
            return None
        return f"{self.__first_name} {self.__last_name}"

    @name.setter
    def name(self, new_name):
        split_name = new_name.split(maxsplit=1)
        if len(split_name) < 2:
            raise ValueError("Add first name and last name (in this order)")
        self.__first_name = split_name[0]
        self.__last_name = split_name[1]

    @property
    def get_first_name(self):
        return self.__first_name

    @property
    def get_last_name(self):
        return self.__last_name

    @get_first_name.setter
    def get_first_name(self, value):
        if not value.strip():
            raise ValueError("First name can't be empty")
        self.__first_name = value.strip()

    @get_last_name.setter 
    def get_last_name(self, value):
        if not value.strip():
            raise ValueError("Last name can't be empty")
        self.__last_name = value.strip()

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, age):
        if age < 18:
            raise ValueError('Person must be 18 year old or older!')

        self.__age = age

    def validate_create_new_user(self):
        if self.__first_name is None and self.__last_name is None or self.__age is None:
            ValueError('Please set Name or Age of the User')

