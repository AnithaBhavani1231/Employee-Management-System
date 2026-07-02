import re
def validate_name(name):
    if name.strip() == "":
        return False
    return True


def validate_salary(salary):
    try:
        salary = float(salary)
        return salary > 0
    except ValueError:
        return False


def validate_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email)


def validate_phone(phone):
    return phone.isdigit() and len(phone) == 10