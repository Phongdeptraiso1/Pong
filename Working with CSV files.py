import csv
def cau1():
    with open('sinh_vien.csv','r') as csvfile:
        csvreader = csv.reader(csvfile)
        for row in csvreader:
            print(row)
def cau2():
    with open('sinh_vien.csv','r') as csvfile:
        csvreader = csv.reader(csvfile)
        header = next(csvreader)
        for row in csvreader:
            print(row)
def cau3():
    with open('sinh_vien.csv','a', newline='') as csvfile:
        csvwriter = csv.writer(csvfile)
        csvwriter.writerow(['SV006', 'Phan Thi G', 'Nu', 7.0, 7.5])
def cau4():
    with open('sinh_vien.csv','r') as csvfile:
        csvreader = csv.reader(csvfile)
        header = next(csvreader)
        sum = 0
        my_list = []
        for row in csvreader:
            sum += float(row[3])
            my_list.append(row[3])
        average_mark = sum/len(my_list)
        print(average_mark)
def cau5():
    with open('sinh_vien.csv','r') as csvfile:
        csvreader = csv.DictReader(csvfile)
        my_list = []
        for row in csvreader:
            my_list.append(row)
        for item in my_list:
            print(f'Họ tên: {item['HoTen']}')
            print(f'Điểm văn: {item['DiemVan']}')
            print('-'*30)
def cau6():
    with open('sinh_vien.csv','r') as csvfile:
        csvreader = csv.DictReader(csvfile)
        my_list = []
        count_nam=0
        count_nu=0
        for row in csvreader:
            my_list.append(row)
        for content in my_list:
            if content['GioiTinh'] == 'Nam':
                count_nam+=1
            else:
                count_nu+=1
        print(f'Có tổng cộng {count_nam} sinh viên nam')
        print(f'Có tổng cộng {count_nu} sinh viên nữ')
def cau7():
    with open('sinh_vien.csv','r') as csvfile:
        csvreader = csv.DictReader(csvfile)
        my_list = []
        list_with_at_least_8_math = []
        for i in csvreader:
            my_list.append(i)
        for row in my_list:
            if float(row['DiemToan'])>=8:
                list_with_at_least_8_math.append(row)
    fields = ['MaSV','HoTen','GioiTinh','DiemToan','DiemVan']
    with open('sinh_vien_gioi.csv','w') as newcsvfile:
        csvrwriter = csv.DictWriter(newcsvfile,fieldnames = fields)
        csvrwriter.writeheader()
        csvrwriter.writerows(list_with_at_least_8_math)
def cau8():
    with open('sinh_vien.csv','r') as csvfile:
        csvreader = csv.DictReader(csvfile)
        my_list = []
        for i in csvreader:
            my_list.append(i)
        for row in my_list:
            row['DiemTB'] = (float(row['DiemToan'])+float(row['DiemVan']))/2
    fields = ['MaSV', 'HoTen', 'GioiTinh', 'DiemToan', 'DiemVan','DiemTB']
    with open('ket_qua.csv','w') as newcsvfile:
        csvwriter = csv.DictWriter(newcsvfile, fieldnames = fields)
        csvwriter.writeheader()
        csvwriter.writerows(my_list)
if __name__ == '__main__':
    cau8()


