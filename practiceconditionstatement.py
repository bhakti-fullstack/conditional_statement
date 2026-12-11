


numbers = [10,-5,0,8,-3,0,15]
p_count = 0
n_count = 0
z_count = 0 
for num in numbers:
    if num>0:
        p_count = p_count+1
    elif num<0:
        n_count = n_count+1
    else:
        z_count = z_count+1

        print(p_count)
        print(n_count)
        print(z_count)





all_marks = [100,56,99,32,45,76,89,91,33,55]
p_count = 0
f_count = 0

for marks in all_marks:
    if marks>=75:
       print(f'{marks} - Distinction')
    elif marks>=60:  
        print(f'{marks} - First class')
    elif marks>=40:
        print(f'{marks} - pass')
    else:
        print(f'{marks} - Fail')

    if marks>=40:
        p_count=p_count+1
    else:
        f_count=p_count+1
print(f"Total pass count : {p_count}")
print(f"Total fail count : {f_count}")





prices = [450,1200,750,2000,300]
total_bill = 0
for price in prices:
    total_bill = total_bill + price

    print(total_bill)
if total_bill>=5000:
    discount = total_bill*20/100
elif total_bill>=3000:
    discount = total_bill*10/100
else:
     discount = 0

final_bill = total_bill-discount
print(f"final_bill: {final_bill}")
orignal_bill: {total_bill}
discount_amount: {discount}
final_bill: {final_bill}




l = ["Python", "AI", "Programming", "Data","Loop","Conditional","code"]
title_count = 0
gt=0
for word in l:
    if len(word)<4:
         print(f"{word} - short word")
    elif len (word)<7:
         print(f"{word} - medium word")
    else:
         print(f"{word} - long word")
    if word.istitle():
         title_count=title_count+1
    if len(word)>5:  
         gt = gt+1
    print(title_count)
    print(gt)

salary = [18000,25000,45000,32000,15000,60000,28000]
total = 0
low = 0
medium = 0
high = 0

for s in salary:
    total += s

    if s < 20000:
        print(s,"low salary")
        low += 1
    elif s < 40000:
        print(s,"medium salary")
        medium += 1
    else:
        print(s,"high salary")
        high += 1

print(f"Total salary: {total}")
print(f"Low salary employees: {low}")
print(f"Medium salary employees: {medium}")
print(f"High salary employees: {high}")



prices = [199.50, 550.00, 1200.75, 80.00, 2500.00, 750.50]
total = 0
for p in prices:

    if p >= 2000:
        discount = p * 25 / 100
    elif p >= 1000:
        discount = p * 15 / 100
    elif p >= 500:
        discount = p * 10 / 100
    else:
        discount = p * 5 / 100

    discount = round(discount, 2)
    final_price = round(p - discount, 2)

    total += final_price

    print("Original Price:", p)
    print("Discount Amount:", discount)
    print("Final Price:", final_price)

print("Total Amount After Discount:", round(total, 2))








