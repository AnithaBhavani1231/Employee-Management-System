import mysql.connector


def connect_db():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Root@123",   # Replace with your actual password if different
            database="employee_db"
        )

        return connection

    except mysql.connector.Error as err:
        print("Database Error:", err)
        return None