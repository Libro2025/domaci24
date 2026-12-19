import os
import pymysql
from dotenv import load_dotenv

load_dotenv()

class Db:

    def __init__(self):
        self.__connection = pymysql.connect(
            host="127.0.0.1",
            user="root",
            password=os.environ["DB_PASSWORD"],
            database="library",
            port=3306,
            cursorclass=pymysql.cursors.DictCursor
        )


    def _get_connection(self):
        return self.__connection

