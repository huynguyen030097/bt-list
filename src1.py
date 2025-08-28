def ex1a():
    keys = ['name', 'age', 'city']
    values = ['Alice', 25, 'New York']

    my_dict = dict(zip(keys, values))

    print(my_dict)

def ex1b():
    dict1 = {'name': 'Alice', 'age': 25}
    dict2 = {'city': 'New York', 'job': 'Engineer'}

    dict1.update(dict2)

    print(dict1)

def ex1c():
    sample_dict = {
        "class": {
            "student": {
                "name": "Mike",
                "marks": {
                    "physics": 70,
                    "history": 80
                }
            }
        }
    }

    history_marks = sample_dict["class"]["student"]["marks"]["history"]

    print(history_marks)

def ex1d():
    keys = ['name', 'age', 'city']
    default_value = 'unknown'

    my_dict = dict.fromkeys(keys, default_value)

    print(my_dict)

def ex1e():
    sample_dict = {
        "name": "Kelly",
        "age": 25,
        "salary": 8000,
        "city": "New York"
    }

    keys_to_extract = ["name", "salary"]

    new_dict = {k: sample_dict[k] for k in keys_to_extract}

    print(new_dict)

def ex1f():
    sample_dict = {
        "name": "Kelly",
        "age": 25,
        "salary": 8000,
        "city": "New York"
    }

    keys_to_delete = ["name", "salary"]

    for k in keys_to_delete:
        sample_dict.pop(k)

    print(sample_dict)

def ex1g():
    my_dict = {'a': 10, 'b': 20, 'c': 30}
    value_to_check = 20

    if value_to_check in my_dict.values():
        print(f"Giá trị {value_to_check} tồn tại trong dictionary.")
    else:
        print(f"Giá trị {value_to_check} không tồn tại trong dictionary.")

def ex1h():
    my_dict = {
        'name': 'Kelly',
        'age': 25,
        'city': 'New York'
    }

    my_dict['location'] = my_dict.pop('city')

    print(my_dict)

def ex1i():
    sample_dict = {
        'Physics': 82,
        'Math': 65,
        'History': 75
    }

    min_item = min(sample_dict.items(), key=lambda item: item[1])

    min_key = min_item[0]

    print(f"Key của giá trị nhỏ nhất là: {min_key}")

def ex1j():
    sample_dict = {
        "class": {
            "student": {
                "name": "Mike",
                "marks": {
                    "physics": 70,
                    "history": 80
                }
            }
        }
    }

    sample_dict["class"]["student"]["marks"]["physics"] = 85

    print(sample_dict)

def ex2():
    def count_characters(text):
        char_count = {}

        for char in text:
            if char in char_count:
                char_count[char] += 1
            else:
                char_count[char] = 1

        return char_count

    paragraph = "Hello, world! This is a simple test paragraph."

    result = count_characters(paragraph.lower())
    print(result)

def ex3():
    def is_prime(num):
        if num <= 1:
            return False
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                return False
        return True

    def create_prime_dict(N):
        prime_dict = {}
        key = 1

        for num in range(2, N):
            if is_prime(num):
                prime_dict[key] = num
                key += 1

        return prime_dict

    N = 30

    prime_numbers_dict = create_prime_dict(N)
    print(prime_numbers_dict)


def ex4():
    employees = {
        1001: {"name": "Alice", "department": "Engineering", "salary": 75000},
        1002: {"name": "Bob", "department": "Sales", "salary": 50000},
        1003: {"name": "Charlie", "department": "Engineering", "salary": 80000},
        1004: {"name": "Dave", "department": "Marketing", "salary": 60000},
        1005: {"name": "Eve", "department": "Sales", "salary": 55000}
    }

    dept_employees = {}

    for emp_id, emp_info in employees.items():
        department = emp_info["department"]

        if department not in dept_employees:
            dept_employees[department] = {}

        employee_details = {
            "name": emp_info["name"],
            "salary": emp_info["salary"]
        }

        dept_employees[department][emp_id] = employee_details

    print(dept_employees)






if __name__ == '__main__':
    ex1a()
    ex1b()
    ex1c()
    ex1d()
    ex1e()
    ex1f()
    ex1g()
    ex1h()
    ex1i()
    ex1j()
    ex2()
    ex3()
    ex4()










