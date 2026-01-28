print("panggi yuli")

#tipe data integer
# contoh data integer
Data_integer = 10
print("Data : " , Data_integer)
print("- bertipe : ", type(Data_integer))

#tipe data float / dengan koma 
data_float = 10.5
print("Data : " , data_float)
print("- bertipe : ", type(data_float))

#tipe Stirng / kumpulan karakter
data_string = "Hello, World!"
print("Data : " , data_string)
print("- bertipe : ", type(data_string))

#tipe boolean / true or false
data_boolean = True
print("Data : " , data_boolean)
print("- bertipe : ", type(data_boolean))

#tipe data list / kumpulan data
data_list = [1, 2, 3, 4, 5]
print("Data : " , data_list)
print("- bertipe : ", type(data_list))

#tipe data tuple / kumpulan data yang tidak bisa diubah
data_tuple = (1, 2, 3, 4, 5)            
print("Data : " , data_tuple)
print("- bertipe : ", type(data_tuple))


#casting tipe data
#mengubah dari satu tipe data ke tipe data lain
#tipe= integer,string, float, boolean
#integer 
Data_integer = 8
print("Data : " ,Data_integer,",type=" ,type (Data_integer))
 
data_float = float(Data_integer)
data_string = str(Data_integer)
data_boolean = bool(Data_integer) # Data boolean akan bernilai True jika Data_integer tidak 0
print("Data float : ", data_float, ",type=", type(data_float))
print("Data string : ", data_string, ",type=", type(data_string))
print("Data boolean : ", data_boolean, ",type=", type(data_boolean))


#Data float
data_float = 8.5

Data_integer = float (data_float)
data_string = str(data_float)
data_boolean = bool(data_float)  # Data boolean akan bernilai True jika data_float tidak 0.0
print("Data integer : ", Data_integer, ",type=", type(Data_integer))
print("Data string : ", data_string, ",type=", type(data_string))   
print("Data boolean : ", data_boolean, ",type=", type(data_boolean))

#Data string
data_string = "10"

Data_integer = int(data_string)  # Mengubah string ke integer
data_float = float(data_string)  # Mengubah string ke float
data_boolean = bool(data_string)  # Data boolean akan bernilai True jika data_string tidak kosong
print("Data integer : ", Data_integer, ",type=", type(Data_integer))
print("Data float : ", data_float, ",type=", type(data_float))
print("Data boolean : ", data_boolean, ",type=", type(data_boolean))

#Data boolean
data_boolean = True

Data_integer = int(data_boolean)  # Mengubah boolean ke integer (True menjadi 1, False menjadi 0)
data_float = float(data_boolean)  # Mengubah boolean ke float (True menjadi 1.0, False menjadi 0.0)
data_string = str(data_boolean)  # Mengubah boolean ke string
print("Data integer : ", Data_integer, ",type=", type(Data_integer))
print("Data float : ", data_float, ",type=", type(data_float))
print("Data string : ", data_string, ",type=", type(data_string))


#materi input user

#data yang dimasukan pasti string
data= input ("masukan data :")
data=int(input("masukan umur :"))
data=float(input("masukan tinggi :"))

#jika ingin mengambil data integer maka
angka = float(input("masukan angka :"))
angka = int(input("masukan angka :"))
print("data : ", angka, ",type : ", type(angka))

 #boolean
biner = bool(int(input("masukan biner :")))

print("data : ", biner, ",type : ", type(biner))
 