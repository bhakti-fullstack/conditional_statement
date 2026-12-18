# '''
# SECTION A : CITY LIST
# # Create the following list once:

# '''
# cities = ["Mumbai", "Solapur","Nagpur","ltur","Nashik","Amravati","Kolhapur","Satara"]

# #print the complete list of cities:
# cities = ["Mumbai", "Solapur","Nagpur","ltur","Nashik","Amravati","Kolhapur","Satara"]
# print(cities)

# #Add "Pune" before "Solapur".
# cities = ["Mumbai", "Solapur","Nagpur","ltur","Nashik","Amravati","Kolhapur","Satara"]
# cities.insert(1,"pune")
# print(cities)

# #Delete "Nagpur" from the list:
# cities = ["Mumbai", "Solapur","Nagpur","ltur","Nashik","Amravati","Kolhapur","Satara"]
# cities.remove("Nagpur")
# print(cities)

# #Replace "ltur" with "Latur".
# cities = ["Mumbai", "Solapur","Nagpur","ltur","Nashik","Amravati","Kolhapur","Satara"]
# cities[3]="Latur"
# print(cities)

# #Access and print the first four cities.:
# cities = ["Mumbai", "Solapur","Nagpur","ltur","Nashik","Amravati","Kolhapur","Satara"]
# print(cities[:4])

# #print the last three cities using slicing.:
# cities = ["Mumbai", "Solapur","Nagpur","ltur","Nashik","Amravati","Kolhapur","Satara"]
# print(cities[-3:])

# #print each cities on a separate line using a for loop:
# cities = ["Mumbai", "Solapur","Nagpur","ltur","Nashik","Amravati","Kolhapur","Satara"]
# for city in cities:
#     print(city)

# #count and print how many cities contain the letter "a" (case-insensitive).
# cities = ["Mumbai", "Solapur","Nagpur","ltur","Nashik","Amravati","Kolhapur","Satara"]
# count = 0
# for city in cities:
#     if "a" in city.lower():
#         count +=1
#         print("9. Count of cities with 'a':",count)


# #print only the cities whose name contain more than six characters. 
# cities = ["Mumbai", "Solapur","Nagpur","ltur","Nashik","Amravati","Kolhapur","Satara"]
# for city in cities:
#     if len(city)>6:
#         print(city)

# # print "Major City" for pune and mumbai, and print "other city" for every other city using a for 
# # loop and conditional statements:
# cities = ["Mumbai", "Solapur","Nagpur","ltur","Nashik","Amravati","Kolhapur","Satara"]
# for city in cities:
#     if city == "pune" or city == "mumbai" :
#         print("Major City")
#     else:
#         print("Other city")


'''
SECTION B: NUMBER LIST
Create the following list once:

'''
numbers = [12,7,24,15,8,31,18,5,40,11]
#print all numbers from the list using a for loop:
for num in numbers:
    print(num)

#print only the even numbers:
numbers = [12,7,24,15,8,31,18,5,40,11]
for num in numbers:
    if num %2 == 0:
        print(num)

#print only the odd numbers:
numbers = [12,7,24,15,8,31,18,5,40,11]
for num in numbers:
    if num%2!=0:
        print(num)

#Calculate and print the sum of all numbers without using sum().
numbers = [12,7,24,15,8,31,18,5,40,11]
total = 0
for num in numbers:
    total += num
print(total)


#calculate and print the total of even numbers only:
total = 0
for num in numbers:
    if num%2 == 0:
        total +=num
print(total)


#count and print how many numbers are greater than 15:
count = 0
for num in numbers:
    if num > 15:
        count +=1
print(count)


#print the numbers divisible by 3:
for num in numbers:
    if num % 3 == 0:
        print(num)

#create a new list  containing the square of each numbers:
numbers = [12,7,24,15,8,31,18,5,40,11]
squares = []
for num in numbers:
    squares.append(num**2)
print(squares)


#find and print the largest numbers without using max()
largest = numbers[0]
for num in numbers:
    if num > largest:
        largest = num
print(largest)


#calculate the sum of even odd numbers separately, then print both totals:
numbers = [12,7,24,15,8,31,18,5,40,11]
sum_even = 0
sum_odd = 0
for num in numbers:
    if num %2 == 0:
        sum_even +=num
    else:
        sum_odd +=num
print(sum_even)
print(sum_odd)

'''
SECTION C:
USE the same numbers list from Section B. Do not create another list.

'''
# print "High" for numbers greater than or equal to 20, "Medium" for numbers 10 to 19, and "low" for
# numbers below 10.
numbers = [12,7,24,15,8,31,18,5,40,11]
for num in numbers:
    if num >= 20:
        print(num, "- High")
    elif num >= 10:
        print(num, "-Medium")
    else:
        print(num, "-Low")

#count how many numbers are even and how many:
numbers = [12,7,24,15,8,31,18,5,40,11]
even_count = 0
odd_count = 0
for num in numbers:
    if num%2 ==0:
        even_count +=1
    else:
        odd_count +=1
print(even_count)
print(odd_count)


#print only numbers divisible by both 2 and 3:
numbers = [12,7,24,15,8,31,18,5,40,11]
for num in numbers:
    if num % 2 == 0 and num % 3 == 0:
        print(num)
