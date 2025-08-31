import random
def bt1():
    lst=[]
    total=0
    for i in range(10):
        ran_num=random.randint(1,100)
        lst.append(ran_num)
        total+=lst[i]
    print(lst)
    print(total)
def bt2():
    lst=[]
    mult=1
    for i in range(10):
        ran_num=random.randint(1,100)
        lst.append(ran_num)
        mult*=lst[i]
    print(lst)
    print(mult)
def bt3():
    lst=[]
    for i in range(10):
        ran_num=random.randint(1,100)
        lst.append(ran_num)
    largest_num=lst[0]
    for i in lst:
        if i>largest_num:
            largest_num=i
    print(lst)
    print(largest_num)
def bt4():
    lst=[]
    for i in range(10):
        ran_num=random.randint(1,100)
        lst.append(ran_num)
    smallest_num=lst[0]
    for i in lst:
        if i<smallest_num:
            smallest_num=i
    print(lst)
    print(smallest_num)
def bt5():
    lst = ['abc', 'xyz', 'aba', '1221']
    result = 0
    for i in lst:
        if (len(i) >= 2) and (i[0] == i[len(i) - 1]):
            result += 1
    print(f"Result: {result}")
def bt7():
    lst = ['abc', 'xyz', 'abc', '1221']
    set_change = set(lst)
    list_change = list(set_change)
    print(list_change)
def bt8():
    lst = []
    if len(lst) > 0:
        print("List is not empty")
    else:
        print("List is empty")
def bt9():
    lst = ['abc', 'xyz', 'abc', '1221']
    new_list = lst.copy()
    print(new_list)
def bt11():
    lst = ['abc', 'xyz', 'abc', '1221']
    lst2 = ['abc', 'banna', 'cherry']
    common_member = "False"
    for word in lst:
        for word2 in lst2:
            if word == word2:
                common_member = "True"
    print(common_member)
def bt12():
    lst = ['Red', 'Green', 'White', 'Black', 'Pink', 'Yellow', 'Cyan', 'Purple']
    del lst[4:6]
    del lst[0]
    print(lst)
def bt14():
    lst = []
    specified_lst = []
    for i in range(10):
        ran_num = random.randint(1, 100)
        lst.append(ran_num)
    print(lst)
    for i in lst:
        if i % 2 != 0:
            specified_lst.append(i)
    print(specified_lst)
def bt15():
    lst = ['Red', 'Green', 'White', 'Black', 'Pink', 'Yellow', 'Cyan', 'Purple']
    change_set = set(lst)
    print(change_set)
def bt19():
    lst1=['red', 'pink', 'yellow']
    lst2=['purple', 'pink', 'blue', 'orange']
    diff1=set(lst1)-set(lst2)
    diff2=set(lst2)-set(lst1)
    total=len(diff1)+len(diff2)
    print("Tổng số phần tử khác nhau:",total)
    print('--------------------------')
    for i in diff2:
        diff1.add(i)
    print(f"Các phần tử khác nhau: {diff1}")
def bt20():
    lst1=['purple', 'pink', 'blue', 'orange']
    for i in lst1:
        so = lst1.index(i)
        print(so)
def bt21():
    lst1 = ['purple', 'pink', 'blue', 'orange']
    result=' '.join(lst1)
    print(result)
def bt22():
    lst1 = ['purple', 'pink', 'blue', 'orange']
    so = lst1.index(str(input("I want to find index of ")))
    print("---------------------")
    print("The index of this word is:", so)
def bt23():
    lst1 = [['purple', 'pink', 'blue'],['red'],['cyan', 'green', 'grey']]
    main_lst=[]
    for i in lst1:
        for item in i:
            main_lst.append(item)
    print(main_lst)
def bt24():
    lst1=['purple', 'pink', 'blue', 'orange']
    lst2=['abc', 'xyz', 'abc', '1221']
    for i in lst1:
        lst2.append(i)
    print(lst2)
def bt25():
    lst1 = ['purple', 'pink', 'blue', 'orange']
    select_randomly = random.choice(lst1)
    print(select_randomly)
def bt27():
    lst=[]
    for i in range(10):
        ran_num=random.randint(1,100)
        lst.append(ran_num)
    print(lst)
    print("---------------------")
    smallest_num=lst[0]
    for num in lst:
        if num<smallest_num:
            smallest_num=num
    lst.remove(smallest_num)
    second_smallest_num=lst[0]
    for num2 in lst:
        if num2<second_smallest_num:
            second_smallest_num=num2
    print(f'Phần tử nhỏ thứ hai trong danh sách là {second_smallest_num}')
def bt28():
    lst = []
    for i in range(10):
        ran_num = random.randint(1, 100)
        lst.append(ran_num)
    print(lst)
    print("---------------------")
    largest_num = lst[0]
    for num in lst:
        if num > largest_num:
            largest_num = num
    lst.remove(largest_num)
    second_largest_num = lst[0]
    for num2 in lst:
        if num2 > second_largest_num:
            second_largest_num = num2
    print(f'Phần tử lớn thứ hai trong danh sách là {second_largest_num}')
def bt30():
    lst1 = ['purple', 'pink', 'blue', 'orange', 'pink']
    rong={}
    for i in lst1:
        if i not in rong:
            rong[i]=1
        else:
            rong[i]+=1
    print(rong)
def bt32():
    lst1 = ['purple', 'pink', 'blue', 'orange', 'pink']
    lst2 = ['red']
    chuoi1=','.join(lst1)
    chuoi2=','.join(lst2)
    if chuoi2 in chuoi1:
        print("List 2 là tập con của list 1")
    else:
        print("List 2 không phải là tập con của list 1")
def bt35():
    sample_list = ['p','q']
    n=int(input("Nhập số bất kì:"))
    new_list=[]
    for i in range(1, n+1):
        for item in sample_list:
            new_list.append(f'{item}{i}')
    print(f"Danh sách ban đầu {sample_list}")
    print(f'Giá trị của n: {n}')
    print(f'Danh sách kết quả: {new_list}')
def bt37():
    lst1 = ['purple', 'pink', 'blue', 'orange', 'pink']
    lst2 = ['purple', 'pink', 'blue', 'orange']
    change_set1 = set(lst1)
    change_set2 = set(lst2)
    common_items = change_set1 & change_set2
    result = ', '.join(common_items)
    print(f'Common items in two lists is {result}')
def bt46():
    lst = []
    odd_num=[]
    for i in range(10):
        ran_num = random.randint(1, 100)
        lst.append(ran_num)
    print(f'Danh sách ban đầu: {lst}')
    print('-----------------------------')
    for num in lst:
        if num%2 != 0:
            odd_num.append(num)
    print(f'Danh sách chứa các số lẻ: {odd_num}')
def bt47():
    lst = ['purple', 'pink', 'blue', 'orange', 'pink']
    elements=input("Nhập gì cũng được:")
    new_list = []
    for i in lst:
        new_list.append(f'{elements} {i}')
    print(new_list)
def bt48():
    lst = [['a', 'b', 'c'],['d', 'e', 'f'],['g', 'h', 'i', 'j'],['k', 'l', 'm', 'n']]
    for i in lst:
        print(i)
def bt49():
    lst1 =  ["Black", "Red", "Maroon", "Yellow"]
    lst2 =  ["#000000", "#FF0000", "#800000", "#FFFF00"]
    empty_list = []
    for i in range(len(lst1)):
        name = lst1[i]
        code = lst2[i]
        new_dict = {
            'color_name': name,
            'color_code': code
        }
        empty_list.append(new_dict)
    print(empty_list)
def bt52():
    lst1 =  ["red", "orange", "green", "blue", "white"]
    lst2 =  ["black", "yellow", "green", "blue"]
    diff1 = set(lst1) - set(lst2)
    diff2 = set(lst2) - set(lst1)
    color1_color2 = list(diff1)
    color2_color1 = list(diff2)
    print(f'Color1-Color2: {color1_color2}')
    print(f'Color2-Color1: {color2_color1}')
def bt54():
    lst = ['p', 'r', 'o', 'g', 'r', 'a', 'm']
    result = ''.join(lst)
    print(result)
def bt55():
    lst_of_dict = [
        {'Name': 'Phong', 'Age': '19'},
        {'Name': 'Vu', 'Age': '27'},
        {'Name': 'Hieu', 'Age': '19'}
    ]
    removed_key = str(input("Nhập key bất kì:"))
    for i in lst_of_dict:
        if removed_key in i:
            i.pop(removed_key)
    print(lst_of_dict)
def bt56():
    chuoi = 'My name is Phong'
    tach_chuoi = chuoi.split()
    print(tach_chuoi)
def bt58():
    lst1 = [1,3,5,7,9,10,11]
    lst2 = [2,4,6,8]
    lst1.remove(lst1[-1])
    lst1.extend(lst2)
    print(lst1)
def bt59():
    lst = ['red', 'blue', 'green', 'black', 'yellow', 'purple', 'pink']
    n_elements = int(input("Kiểm tra phần tử thứ:"))
    result=''
    print('----------------------------')
    for i in lst:
        index_change = lst.index(i)
        if index_change==n_elements:
            result = f'Phần tử thứ {n_elements} có tồn tại trong danh sách'
        else:
            result = f'Phần tử thứ {n_elements} không tồn tại trong danh sách'
    print(result)
def bt62():
    chuoi = list(str(input('Nhập chuỗi bất kì:')))
    print(*chuoi, sep=' ')
def bt63():
    sample_list = [1,2,3,4]
    given_string = str(input("Nhập chuỗi bất kì:"))
    new_list=[]
    for i in sample_list:
        new_list.append(f'{given_string}{i}')
    print(f"Expected output: {new_list}")
def bt64():
    lst = ['red', 'blue', 'green', 'black', 'yellow', 'purple', 'pink']
    clone_lst = lst.copy()
    print(f'Main list: {lst}')
    print("-------------------")
    print(f'Clone list: {clone_lst}')
def bt65():
    original_list = [3, 4, 0, 0, 0, 6, 2, 0, 6, 7, 6, 0, 0, 0, 9, 10, 7, 4, 4, 5, 3, 0, 0, 2, 9, 7, 1]
    empty_list = []
    empty_list_2 = []
    for digits in original_list:
        if digits!=0:
            empty_list.append(digits)
        if digits==0:
            empty_list_2.append(digits)
    empty_list.extend(empty_list_2)
    print(f'Move all zero digits to end of the said lists of numbers:\n{empty_list}')
def bt68():
    lst = [1,2,3]
    lst2 = [2,3,4]
    print(lst2+lst)
def bt67():
    lst = []
    greater_list = []
    specified_num = int(input('Nhập số bất kì:'))
    print('---------------------------')
    for i in range(10):
        ran_num = random.randint(1,100)
        lst.append(ran_num)
    for num in lst:
        if num>specified_num:
            greater_list.append(num)
    print(f'Danh sách ban đầu: {lst}')
    print(f'Danh sách các số lớn hơn {specified_num}: {greater_list}')
def bt70():
    sample_list = [[10, 20], [40], [30, 56, 25], [10, 20], [33], [40]]
    empty_list = []
    for i in sample_list:
        if i not in empty_list:
            empty_list.append(i)
        else:
            sample_list.remove(i)
    print(sample_list)
def bt72():
    original_list = [0, 10, [20, 30], 40, 50, [60, 70, 80], [90, 100, 110, 120]]
    flatten_list = []
    for i in original_list:
        if isinstance(i, list):
            for elements in i:
                flatten_list.append(elements)
        else:
            flatten_list.append(i)
    print(f'Flatten list:\n {flatten_list}')
def bt81():
    original_list = [1, 1, 2, 3, 4, 4, 5, 1]
    ran_num = random.choices(original_list, k=3)
    print(ran_num)
def bt83():
    original_list = [22.4, 4.0, -16.22, -9.1, 11.0, -12.22, 14.2, -5.2, 17.5]
    print(f'Danh sách gốc:\n {original_list}')
    rounded_list = []
    for num in original_list:
        rounded_num = round(num)
        rounded_list.append(rounded_num)
    print(f'Danh sách các phần tử đã làm tròn (rounded list):\n {rounded_list}')
    print("--------------------------------")
    total = sum(rounded_list)
    print(f'Tổng các phần tử của rounded list: {total}')
    print("--------------------------------")
    len_of_list = len(rounded_list)
    result = total * len_of_list
    print(f'Độ dài của rounded list: {len_of_list}')
    print("--------------------------------")
    print(f'Tích của tổng các phần tử và độ dài của danh sách là {result}')
def bt84():
    original_list = [22.4, 4.0, 16.22, 9.1, 11.0, 12.22, 14.2, 5.2, 17.5]
    print(f'Original list:\n{original_list}')
    rounded_list = []
    for num in original_list:
        rounded_num = round(num)
        rounded_list.append(rounded_num)
    print(f'Rounded list:\n{rounded_list}')
    print('-----------------------------------')
    maximum_value = rounded_list[0]
    for i in rounded_list:
        if i>maximum_value:
            maximum_value=i
    print(f'Maximum value: {maximum_value}')
    print('-----------------------------------')
    minimum_value = rounded_list[0]
    for o in rounded_list:
        if o<minimum_value:
            minimum_value=o
    print(f'Minumum value: {minimum_value}')
    print('-----------------------------------')
    expected_list = []
    for elements in rounded_list:
        result = elements * 5
        expected_list.append(result)
    expected_list.sort()
    print("The unique numbers in ascending order separated by space:\n",*expected_list,sep=" ")
def bt89():
    original_list1 = [[1, 3], [5, 7], [9, 11]]
    original_list2 = [[2, 4], [6, 8], [10, 12, 14]]
    zipped_list = []
    for i1,i2 in zip(original_list1,original_list2):
        combined_list = i1 + i2
        zipped_list.append(combined_list)
    print(f'Zipped list:\n {zipped_list}')
def bt90():
    original_list = [[2, 4], [[6, 8], [4, 5, 8]], [10, 12, 14]]
    print(f'Original list:\n{original_list}')
    empty_list = []
    count=0
    for i in original_list:
        if i not in empty_list:
            count+=1
    print(f'Numbers of list in said lists of list:\n{count}')
def bt91():
    original_list = [[12], [1, 3], [1, 34, 5, 7], [9, 11], [3, 5, 7]]
    maximum_len = original_list[0]
    minimum_len = original_list[0]
    for i in original_list:
        if len(i) > len(maximum_len):
            maximum_len = i
        if len(i) < len(minimum_len):
            minimum_len = i
    print(f'List with maximum length of lists:\n({len(maximum_len)}, {maximum_len})')
    print(f'List with minimum length of lists:\n({len(minimum_len)}, {minimum_len})')

if __name__ == '__main__':
