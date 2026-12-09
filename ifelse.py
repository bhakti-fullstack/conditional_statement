
# print("coding1")
# num = int(input("Enter Number: "))
# print(f'{num}is divisible by 5')
# print("coding2")


# print("Coding1")
# num = int(input("Enter Number:"))
# if num%5 == 0:
#     print(f'{num}is Divisible by 5')
#     print("coding2")


# numbers = [1,2,-3,4,5,-6,7,8,-9,10]
# square = []
# for num in numbers:
#     if num in numbers:
#         if num>0:
#             sq = num**2
#             square.append(sq)
# print(square)


# students = ["vijay", "pavan", "varun","vaibhav","sujay","arun","kunal","ajay"]
# new_list = []
# for name in students:
#     if name.startswith("v"):
#         new_list.append(name)
# print(new_list)


# students = ["vijay","pavan","varun","vaibhav","sujay","arun","kunal","ajay"]
# st = []
# for name in students:
#     if len(name) ==5:
#         st.append(name)
# print(st)        



# print("start")
# num = int(input("enter number"))
# if num>=50:
#     print(f"{num}is GTE 50")
# else:
#     print(f"{num}is 50")
# print("stop")

# num = int(input("Number: "))
# print(f'{num}is POSITIVE number')

# print(f'{num}is NEGATIVE number')



# num = int(input("number: "))
# if num%2==0:
#     print(f'{num}is Even number')
# else:
#     print(f"{num}is odd number")


#WAP to check Result----->pass or fail

marks = eval(input("Marks: "))
if marks>=40:
    print("pass")
else:
    print("fail")

#WAP to cal final Bill amount after discount

bill_amount = eval(input("Enter Bill Amount: "))
if bill_amount>=5000:
    discount_amount = bill_amount*10/100
    final_bill_amount = bill_amount-discount_amount
    print(final_bill_amount)
else:
    discount_amount = bill_amount*5/100
    final_bill_amount = bill_amount-discount_amount
    print(final_bill_amount)
    


