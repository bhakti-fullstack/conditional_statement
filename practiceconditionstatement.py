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
