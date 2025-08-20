# 1.
x="Hello world"
print(len(x))
# 2.
chuoi="google.com"
ky_tu={}
for i in chuoi:
    if i not in ky_tu:
        ky_tu[i] = 1
    else:
        ky_tu[i]+=1
print(ky_tu)
# 3.
chuoi3="Tuan Phong"
if len(chuoi3)>=2:
    print(chuoi3[0:2]+chuoi3[-2:len(chuoi3)])
else:
    print("Empty String")
# 4.
chuoi4="apple"
first_char=chuoi4[0]
phan_con_lai=chuoi4[1:]
if first_char in phan_con_lai:
    char_was_changed=phan_con_lai.replace(first_char,"$")
    print(first_char + char_was_changed)
else:
    print(chuoi4)
# 5.
chuoi51="abc"
chuoi52="xyz"
first_char_chuoi51=chuoi51[0:2]
first_char_chuoi52=chuoi52[0:2]
print(chuoi51.replace(first_char_chuoi51,first_char_chuoi52),chuoi52.replace(first_char_chuoi52,first_char_chuoi51))
# 6.
chuoi6="abc"
if len(chuoi6)>=3 and "ing" not in chuoi6:
    print(chuoi6+"ing")
if "ing" in chuoi6:
    print(chuoi6+"ly")
if len(chuoi6)<3 and "ing" in chuoi6:
    print(chuoi6)
# 7.
chuoi7="The lyrics is not that poor!"
stt_not=chuoi7.find("not")
stt_poor=chuoi7.find("poor")
if "not" in chuoi7 and "poor" in chuoi7 and stt_not<stt_poor:
    doan_cat=chuoi7[stt_not:stt_poor+4]
    print(chuoi7.replace(doan_cat,"good"))
else:
    print(chuoi7)
# 8.
danh_sach=str(input("Nhap danh sach:"))
tu_dai_nhat=max(danh_sach.split(), key=len)
print("Longest words:",tu_dai_nhat)
print("Length of the longest word:",len(tu_dai_nhat))
# 9.
chuoi9=str(input("Nhap chuoi bat ki:"))
n=int(input("Nhap so bat ki:"))
phan_dau=chuoi9[0:n]
phan_cuoi=chuoi9[n+1:len(chuoi9)]
print(phan_dau+phan_cuoi)
# 10.
chuoi10="Individual"
phan_dau1=chuoi10[0]
phan_giua=chuoi10[1:len(chuoi10)-1]
phan_cuoi1=chuoi10[len(chuoi10)-1]
print(phan_cuoi1+phan_giua+phan_dau1)
# 11.
chuoi11="Hello World"
chuoi_ket_qua=chuoi11[1::2]
print(chuoi_ket_qua)
# 12.
chuoi12="Tran Minh Tuan Phong"
chuoi_rong={}
for i in chuoi12:
    if i not in chuoi_rong:
        chuoi_rong[i]=1
    else:
        chuoi_rong[i]+=1
print(chuoi_rong)
# 13.
chuoi13=str(input("Nhap chuoi bat ki:"))
print(chuoi13.upper(),",",chuoi13.lower())
# 17.
chuoi17="Python"
hai_ky_tu_cuoi=chuoi17[-2:len(chuoi17)]
if len(chuoi17)>=2:
    print(hai_ky_tu_cuoi+hai_ky_tu_cuoi+hai_ky_tu_cuoi+hai_ky_tu_cuoi)
else:
    print("Khong thoa dieu kien")
# 18.
chuoi18="pingpong"
ba_ky_tu_dau=chuoi18[0:3]
if len(chuoi18)>=3:
    print(ba_ky_tu_dau)
else:
    print(chuoi18)
# 20.
chuoi20="Com chien duong chau"
if len(chuoi20)%4==0:
    print(chuoi20[::-1])
else:
    print(chuoi20)
# 21.
chuoi21="Pineapple"
bon_ky_tu_dau=chuoi21[:4]
all_upper=sum(1 for i in bon_ky_tu_dau if i.isupper())
if all_upper>=2:
    print(chuoi21.upper())
else:
    print(chuoi21)
# 22.
chuoi22="Hello World"
ket_qua="".join(sorted(chuoi22))
print(ket_qua)
# 26.
import textwrap
chuoi26="Mot con vit xoa ra hai cai canh, no keu rang 'cap cap cap cap cap cap', gap ho nuoc no bi ba bi bom, luc len bo vay cai canh cho kho"
print(textwrap.fill(chuoi26, width=50))
# 30.
number30=45.23678
print(f"{number30:.2f}")
# 31.
number31=2.345,-3.579
for i in number31:
    print(f"{i:+.2f}")
# 32.
number32=2.345,-3.579
for i in number32:
    print(f"{i:+.0f}")
# 34.
number33="56"
width=int(input("Nhap so nguyen bat ki:"))
for i in number33:
    print(i.ljust(width,"*"))
# 35.
number35=34000
print(f"{number35:,}")
# 36.
number36=35
print(f"{number36:%}")
# 37.
number37=5456
width37=10
left_aligned=f"{number37:<{width37}}"
right_aligned=f"{number37:>{width37}}"
center_aligned=f"{number37:^{width37}}"
print(left_aligned)
print(right_aligned)
print(center_aligned)
# 38.
chuoi38="Individual"
rong={}
for i in chuoi38:
    if i not in rong:
        rong[i]=1
    else:
        rong[i]+=1
print(rong)
# 39.
chuoi39="Phong is handsome"
print(chuoi39[::-1])
# 40.
chuoi40="My name is Phong"
chuoi_con=(chuoi40.split(" ")[::-1])
print(" ".join(chuoi_con))
# 41.
chuoi42="Hello World"
ky_tu_muon_xoa=str(input("Nhap ki tu bat ki:"))
print(chuoi42.replace(ky_tu_muon_xoa," "))
# 42.
chuoi42="awghtjndwafwfwedwdwfrghrgrhtjntnbbb"
luu_tru={}
for i in chuoi42:
    if i not in luu_tru:
        luu_tru[i]=1
    else:
        luu_tru[i]+=1
print("So lan lap lai cua cac ky tu:", luu_tru)
# 43.
pi=3.14
CD_hcn=10
CR_hcn=6
BK=7.5
CC_ht=10.4
dt_hcn=CD_hcn*CR_hcn
tt_ht=pi*BK**2*CC_ht
print(f"Dien tich hinh chu nhat:{dt_hcn} cm\u00B2")
print(f"The tich hinh tru:{tt_ht:.2f} cm\u00B3")
# 44.
chuoi44="w3resource"
for i in range(len(chuoi44)):
    print("Current character", chuoi44[i], f"position at {i}")
# 46.
chuoi46="The quick brown fox jumps over the lazy dog."
print(chuoi46.split(" "))
# 45.
chuoi45="Con cho"
print(chuoi45.isalpha())
# 47.
chuoi47="INDIVIdual"
n_character=int(input("Nhap so nguyen bat ki:"))
n_ky_tu_dau=chuoi47[:n_character]
cac_ky_tu_con_lai=chuoi47[n_character:]
bo_in_hoa=n_ky_tu_dau.lower()
print(bo_in_hoa+cac_ky_tu_con_lai)
# 48.
chuoi48="32.054,23"
chuoi48=chuoi48.replace("."," ")
chuoi48=chuoi48.replace(",",".")
chuoi48=chuoi48.replace(" ",",")
print(chuoi48)
# 50.
chuoi50="The quick brown fox jumps over the lazy dog."
print(chuoi50.rsplit(" ",1))
# 57.
chuoi57="The quick brown fox jumps over the lazy dog."
tach_chuoi=chuoi57.split(" ")
chuoi_moi="".join(tach_chuoi)
print(chuoi_moi)
# 58.
chuoi58="Tran Minh Tuan Phong"
space=""
non_space=""
for i in chuoi58:
    if i==" ":
        space+=i
    else:
        non_space+=i
print(space+non_space)
# 59.
chuoi59="Tran Minh Tuan Phong"
ko_gi_ca={}
for i in chuoi59:
    if i not in ko_gi_ca:
        ko_gi_ca[i]=1
    else:
        ko_gi_ca[i]+=1
ket_qua_59=max(ko_gi_ca, key=ko_gi_ca.get)
print("Ky tu xuat hien nhieu nhat:",ket_qua_59)
# 62.
chuoi62="Tuan Phong nam nay 40 tuoi, co 1 vo va 3 nguoi con, dua con ut 2 tuoi, con giua 10 tuoi va con ca 16 tuoi"
total=sum(int(i) for i in chuoi62 if i.isdigit())
print(total)
# 73.
chuoi73="Tran Minh Tuan Phong sinh nam 2006, email: phongtranminhtuan@gmail.com"
lower=upper=special=numeric=0
for i in chuoi73:
    if i.isdigit():
        numeric+=1
    elif i.islower():
        lower+=1
    elif i.isupper():
        upper+=1
    else:
        special+=1
print("So ky tu in hoa:", upper)
print("So ky tu thuong:", lower)
print("So ky tu so:", numeric)
print("So ky tu dac biet:", special)
# 76.
chuoi76="helloworld"
k=int(input("Nhap so bat ki:"))
l=len(chuoi76)
if k<l:
    ket_qua_76=l-(k-1)
    print(ket_qua_76)
else:
    print("No substrings")
# 79.
chuoi79="Tran Minh Tuan Phong beo"
longest_word=max(chuoi79.split(), key=len)
smalles_word=min(chuoi79.split(), key=len)
print(f"Longest word:{longest_word}",","f"Smallest word:{smalles_word}")
# 82.
import textwrap
chuoi82="The quick brown box."
width82=10
print(textwrap.fill(chuoi82, width82))
# 83.
number83=25
decimal_format=f"{number83:d}"
octal_format=f"{number83:o}"
hexadecimal_format=f"{number83:X}"
binary_format=f"{number83:b}"
print(decimal_format, octal_format, hexadecimal_format, binary_format)
# 84.
chuoi84="INDIvidual"
print(chuoi84.swapcase())
# 85.
y=[111, 12, 45, 67, 109]
ket_qua_85=""
for i in range(len(y)):
    hex_format=f"{y[i]:x}"
    ket_qua_85+=hex_format
print(ket_qua_85)
# 86.
chuoi86="Anbatocom"
ki_tu_chi_dinh=str(input("Nhap ki tu bat ki:"))
xoa=chuoi86.replace(ki_tu_chi_dinh,"")
print(xoa)













