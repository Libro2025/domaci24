from datetime import date, datetime, timedelta
from models.User import User
from models.Db import Db

db = Db()

print('You can choose from some of the options listed below.')
print('(Option 1) -> Add new Customer\n'
      '(Option 2) -> Show all Customers\n'
      '(Option 3) -> Show available Cars\n'
      '(Option 4) -> Show rented Cars\n'
      '(Option 0) -> Exit')

allowed_options = [0, 1, 2, 3, 4]
option = None

while option is None:
    option = input('Choose one of those options: ')
    while not option.isdigit() or int(option) not in allowed_options:
        option = input('Choose again! Allowed options are [0, 1, 2, 3 or 4]: ')
    option = int(option)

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

        print(f'New user created! -> {new_user.get_first_name} {new_user.get_last_name}')
        option = None

    elif option == 2:
        cursor = db.get_connection().cursor()
        cursor.execute("SELECT * FROM users")
        for user in cursor.fetchall():
            print(user['first_name'], user['last_name'], user['age'])
        option = None



    elif option == 3 or option == 4:
        cursor = db.get_connection().cursor()
        cursor.execute("SELECT model, rented_until FROM cars WHERE rented = %s", (option == 4,))

        for car in cursor.fetchall():
            if option == 4:
                print(car['model'], '-> rented until', car['rented_until'])
                if car['rented_until'] == date.today():
                    end = datetime.combine(car['rented_until'] + timedelta(days=1), datetime.min.time())
                    hours_left = int((end - datetime.now()).total_seconds() // 3600)
                    print(f'Last day! {hours_left} hours left.')
            else:
                print(car['model'])
        option = None

    elif option == 0:
        print('Bye!')

db.get_connection().close()