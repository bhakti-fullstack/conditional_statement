# print("start")
# num = int(input("num: "))
# if num>0:
#     print(f"{num}is positive")
# elif num<0:
#     print(f"{num}is negative")
# else:
#     print(f"{num}is zero")
#     print("the end")


#marks = eval(input("enter marks: "))
# if marks>=90:
#     print("grade A+")
# elif marks>=80:
#     print("grade A-")
# elif marks>=70:
#     print("grade B+")
# elif marks>=60:
#     print("grade B-")
# else:
#     print("grade c")


# number = eval(input("enter number:"))
# if number%3==0:
#     print("number is divisible by 3")
 
#     print("number is divisible by 5")
# elif number%3==0 and number%5==0:
#     print("number is divisible by 3 and 5")
# else:
#     print("number is not divisible by 3 and 5")


# data = [10,20,30,6.7,8.9,90,4.5,"Raj","pavan",7.1,88,"python"]
# int_data = []
# float_data = []
# str_data = []

# for value in data:
#   if type(value) == int:
#     int_data.append(value)

#   elif type(value) == float:
#     float_data.append(value)

#   elif type(value) == str:
#    str_data.append(value)

#   print("integer",int_data)
#   print("float",float_data)
#   print("string",str_data)


# numbers = [11,22,33,[1,2,3],44,55,[4,5,6],[7,8],66]
# x=[]
# for num in numbers:
#     if type(num)==list:
#      for i in num:
#         x.append(i)
# else:
#     x.append(num)

#     print(x)


data = "kunal@1234-raut#768"
char_data = []
num_data = []
special_data = []

for value in data:
    if value.isalpha():
        char_data += value

    elif value.isdigit():
        num_data += value

    else:
        special_data += value

        print("alphabets:",char_data)
        print("numbers:",num_data)
        print("special characters:",special_data)






















