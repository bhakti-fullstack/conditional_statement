
"it is unordered , mutable,HC of immutable element only , not"


numbers = {11,22,33,44,55,66}
print(type(numbers))
print(numbers)

numbers.add(77)           #add
print(numbers)

l = [10,5.6,"true",[11,22,3],{6,8,9}]
print(l)

numbers = [11,2,11,4,5,66,11,45,56]
print(numbers)



#s1 = {10,20,30,40,50}
#s2 = {30,40,50,60,70}        #intersection
#print(s1.intersection(s2))
#print(s1)

# b1348 = {"sujay" ,"ajay","rahul","pramod","shubham"}
# b1352 = {"kunal" ,"shivam","rahul","pramod","shubham","dev"}
# b1258 = {"umesh" ,"ganesh,","shubham"}
# s = s1.intersection(s2)
#print(s)


s1 = {10,20,30,40,50}
s2 = {30,40,50,60,70} 

#s1.update({400})       
#print(s1)    #output:10,20,30,40,50,400       


#print(s1.copy()) #output:10,20,30,40,50

#s2.remove(70)
#s1.add(70)
#print(s1)   #output:10,20,30,40,50,70
#print(s2)

#s1.remove(50)   #remove
#print(s1)   #output:10,20,30,40

#s1.discard(40)  #discard
#print(s1)   #output:10,20,30

#s1.pop()    #pop
#print(s1)   #output:10,20,30,40

#s1.clear()  #clear
#print(s1)

#s1.issubset(s2)
#print(s1)   #output:10,20,30,40,50
#s2.issubset(s1)
#print(s2)   #output:30,40,50,60,70

#s1.issuperset(s2)
#print(s1)   #output:10,20,30,40,50
#s2.issuperset(s1)
#print(s2)   #output:30,40,50,60,70

s1 = {10,20,30,40,50}
s2 = {30,40,50,60,70} 

s1.union(s2)
print(s1)





