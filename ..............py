import random
from gc import garbage

from pywin.idle.IdleHistory import History


def bt19():
    lst1 = ['abc', 'xyz', 'mnp']
    lst2 = ['abc', 'oxy', 'banana']
    diff_char = 0
    for char1 in lst1:
        for char2 in lst2:
            if char1 == char2:
                diff_char += 1
    print(f'The difference between the two lists: {diff_char}')
def set1set2():
    sth=set()
    for x in range(11):
        x=random.randint(1,100)
        sth.add(x)
        toi_da = nho_nhat = list(sth)[0]
        for i in sth:
            if i>toi_da:
                toi_da=i
            elif i<nho_nhat:
                nho_nhat=i
    print(sth)
    print("-------------------------------")
    print(f'Gia tri lon nhat la {toi_da}')
    print(f'Gia tri nho nhat la {nho_nhat}')
    print("-------------------------------")
    given_value=int(input("Nhap so bat ki:"))
    print("Given value is present in a set" if given_value in sth else "Given value is not in a set")
    print("-------------------------------")
    print('Goodbye')
def set3():
    A={1,2,3,4,5}
    B={1,4,5,6,7}
    if A&B:
        print("Two given sets have elements in common")
    else:
        print("Two given sets have no elements in common")
def set5():
    st1={1,2,3,4,5}
    st2={3,4,5,6,7}
    st2_thieu=st1-st2
    st1_thieu=st2-st1
    print(f'So voi st1, st2 thieu: {st2_thieu}')
    print(f'So voi st2, st1 thieu: {st1_thieu}')
def testdict():
    company_org_chart={
        "Marketing":{
            "ID234": "Phong"
        },
        "Sale":{
            "ID333": "Hieu",
            "ID999": "Quan"
        },
        "Engineering":{
            "ID666": "Nguyen",
            "ID859": "Phuc"
        }
    }
    print(company_org_chart["Marketing"]["ID234"])
def dict11a():
    lst1=['banana', 'cherry', 'apple']
    lst2=['abc', 'xyz', 'mnp']
    my_dict={}
    for i in range(len(lst1)):
        my_dict[lst1[i]] = lst2[i]
    print(my_dict)
def dict11b():
    dict1={'Ten': 'Phong', 'Tuoi': '19', 'Nam sinh': '2006'}
    dict2={'Noi sinh': 'Dong Nai', 'Que quan': 'Long Thanh'}
    dict1.update(dict2)
    print(dict1)
def dict11c():
    my_dict = {'history': 'value of history', 'name': 'example'}
    print(my_dict['history'])
def dict11d():
    keys = ['a', 'b', 'c']
    my_dict = {key: [] for key in keys}
    print(my_dict)
def dict11e():
    original_dict = {'name': 'Alice', 'age': 30}
    keys_to_extract = ['name', 'city']
    new_dict = {key: original_dict.get(key) for key in keys_to_extract}
    print(new_dict)
def dict11f():
    my_dict = {
        'name': 'Alice',
        'age': 30,
        'city': 'New York',
        'occupation': 'Engineer'
    }
    keys_to_delete = ['age', 'occupation']
    for key in keys_to_delete:
        if key in my_dict:
            del my_dict[key]
    print(my_dict)
def dict11g():
    my_dict = {'a': 10, 'b': 20, 'c': 30}
    value_to_check = 20
    if value_to_check in my_dict.values():
        print("Value exists!")
    else:
        print("Value does not exist.")
def dict11h():
    my_dict = {'name': 'An', 'age': 30, 'city': 'Hà Nội'}
    my_dict['full_name'] = my_dict.pop('name')
    print(my_dict)
def dict11i():
    my_dict = {'a': 100, 'b': 200, 'c': 50, 'd': 300}
    min_key = min(my_dict, key=my_dict.get)
    print(min_key)
def dict11j():
    nested_dict = {
        'person1': {
            'name': 'An',
            'age': 30,
            'details': {
                'city': 'Hà Nội',
                'occupation': 'Developer'
            }
        },
        'person2': {
            'name': 'Bình',
            'age': 25,
            'details': {
                'city': 'TP. Hồ Chí Minh',
                'occupation': 'Designer'
            }
        }
    }
    nested_dict['person1']['details']['occupation'] = 'Data Scientist'
    nested_dict['person2']['details']['city'] = 'Đà Nẵng'
    print(nested_dict)
def dict12():
    s='Hello there, what is your name?, my name is Phong, I am 19 years old'
    stat={}
    for i in s:
        if i not in stat:
            stat[i]=1
        else:
            stat[i]+=1
    print(stat)
def dict13():
    limit = int(input("Nhap so nguyen bat ki"))
    primes_dict = {}
    key_counter = 1
    print(f"Bắt đầu tìm kiếm số nguyên tố nhỏ hơn {limit}...")
    for number in range(2, limit):
        is_prime = True
        for i in range(2, number):
            if number % i == 0:
                is_prime = False
                break
        if is_prime:
            primes_dict[key_counter] = number
            key_counter += 1
    print("\nKết quả:")
    print(f"Từ điển số nguyên tố nhỏ hơn {limit}:")
    print(primes_dict)
def dict4():
    employees = {
        1001: {"name": "Alice", "department": "Engineering", "salary": 75000},
        1002: {"name": "Bob", "department": "Sales", "salary": 50000},
        1003: {"name": "Charlie", "department": "Engineering", "salary": 80000},
        1004: {"name": "Dave", "department": "Marketing", "salary": 60000},
        1005: {"name": "Eve", "department": "Sales", "salary": 55000}
    }
    dept_employees = {}
    for employee_id, employee_info in employees.items():
        department = employee_info["department"]
        if department not in dept_employees:
            dept_employees[department] = {}
        employee_data_without_dept = employee_info.copy()
        del employee_data_without_dept["department"]
        dept_employees[department][employee_id] = employee_data_without_dept
    print(dept_employees)
if __name__ == '__main__':
    dict11a()
    dict11b()
    dict11c()
    dict11d()
    dict11e()
    dict11f()
    dict11g()
    dict11h()
    dict11i()
    dict11j()
    dict12()
    dict13()
    dict4()

    # b1:lấy department đưa dô set
    # b2: lấy các mẫu tin thuộc về mỗi department, cấu trúc nó lai