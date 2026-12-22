from models.Car import Car
from models.User import User
from models.Db import Db

db = Db()

print('You can choose from some of the options listed below.')
print('(Option 1) -> Add new Customer\n'
      '(Option 2) -> Show all Customers\n'
      '(Option 3) -> Show available Cars\n'
      '(Option 4) -> Show rented Cars:')

allowed_options = [1, 2, 3, 4]
option = None

while option is None:
    option = int(input('Choose one of those 4 options: '))
    while option not in allowed_options:
        option = int(input('Choose again! Allowed options are [1, 2, 3 or 4]: '))

    if option == 1:
        new_user = User()
        first_name = user_name = new_user.get_first_name = input('Enter first name of the user: ')
        last_name = user_age = new_user.get_last_name = input('Enter last name of the user: ')
        age = new_user.age = int(input('Enter age of the user: '))
        new_user.validate_create_new_user()

        cursor = db.get_connection().cursor()
        cursor.execute(
            "INSERT INTO users (first_name, last_name, age) VALUES (%s, %s, %s)",
            (new_user.get_first_name, new_user.get_first_name, new_user.age)
        )
        db.get_connection().commit()
        db.get_connection().close()

        print(f'New user created! -> ')
        option = None
    elif option == 2:
        print(User.users)
        option = None
    elif option == 3 or option == 4:

        for brands in Car.allowed_models:
            for car in Car.allowed_models[brands]:
                if not car['rented'] and option == 3:
                    print(car['model'])
                elif car['rented'] and option == 4:
                    print(car['model'])
