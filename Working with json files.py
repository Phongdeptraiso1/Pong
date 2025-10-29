import json
with open('employees.json','r') as e:
    dict = json.load(e)
    sum1 = 0
    sum2 = 0
    count1 = 0
    count2 = 0
    for employee, infor in dict.items():
        if infor['dept'] == "r&d":
            sum1 += infor['salary']
        if infor['dept'] == "acc":
            sum2 += infor['salary']
        if 'Nguyen' in infor['name']:
            count1 += 1
        if 'gmail' in infor['email']:
            count2 += 1
    print(f'Câu 1:\n Tổng lương của phòng ban r&d là: {sum1}\n Tổng lương của phòng ban acc là:{sum2}')
    if count1 > 0:
        print(f'Câu 2:\n Có {count1} người họ Nguyễn.')
    else:
        print('Câu 2:\n Không có ai họ Nguyễn.')
    if count2 > 0:
        print(f'Câu 3:\n Có {count2} người dùng gmail.')
    else:
        print('Câu 3:\n không có ai dùng gmail.')





