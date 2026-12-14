#create a dictionary containing information about 5 students.
# students = {
#     101: {
#         "name": "Bhakti",
#         "python": 85,
#         "sql": 78,
#         "powerbi": 92
#     },
#     102: {
#         "name": "Priya",
#         "python": 65,
#         "sql": 72,
#         "powerbi": 68
#     },
#     103: {
#         "name": "dhanshree",
#         "python": 90,
#         "sql": 88,
#         "powerbi": 95
#     },
#     104: {
#         "name": "sneha",
#         "python": 40,
#         "sql": 30,
#         "powerbi": 55
#     },
#     105: {
#         "name": "pranali",
#         "python": 75,
#         "sql": 80,
#         "powerbi": 70
#     }
# }

# grade_count = {
#     "A+": 0,
#     "A": 0,
#     "B": 0,
#     "C": 0,
#     "D": 0,
#     "Fail": 0
# }

# highest_percentage = 0
# topper = ""



# # Total, Percentage and Grade

# for roll, data in students.items():

#     total = data["python"] + data["sql"] + data["powerbi"]

#     percentage = total / 300 * 100

#     if percentage >= 90:
#         grade = "A+"
#     elif percentage >= 80:
#         grade = "A"
#     elif percentage >= 70:
#         grade = "B"
#     elif percentage >= 60:
#         grade = "C"
#     elif percentage >= 35:
#         grade = "D"
#     else:
#         grade = "Fail"

#     print("\nRoll No:", roll)
#     print("Name:", data["name"])
#     print("Total Marks:", total)
#     print("Percentage:", round(percentage, 2))
#     print("Grade:", grade)

#     grade_count[grade] += 1
 

# # students with at least 75%
# if percentage >= 75:
#     print("Scored at least 75%:",data["name"])

# # Failed in any subject 
# if data["python"]< 35 or data ["sql"] < 35 or data ["powerbi"] < 35:
#     print("failed in a subject:", data["name"])

# # Highest percentage
# if percentage > highest_percentage:
#     highest_percentage = percentage
#     topper = data["name"]


# # Display Topper
# print("\nHighest percentage student:")
# print("name", topper)
# print("percentage:", highest_percentage)

# # Grade Count
# print("\nGrade Category Count:")

# for grade, count in grade_count.items():
#     print(grade, ":", count)





   
    
# # create a dictionary to store at least 8 products.
# products = {
#     101: {
#         "name": "Laptop",
#         "category": "Electronics",
#         "price": 55000,
#         "stock": 5
#     },
#     102: {
#         "name": "Mobile",
#         "category": "Electronics",
#         "price": 18000,
#         "stock": 12
#     },
#     103: {
#         "name": "Tab",
#         "category": "Electronics",
#         "price": 25000,
#         "stock": 8
#     },
#     104: {
#         "name": "Headphone",
#         "category": "Accessories",
#         "price": 2500,
#         "stock": 20
#     },
#     105: {
#         "name": "mouse",
#         "category": "Accessories",
#         "price": 800,
#         "stock": 4
#     },
#     106: {
#         "name": "Monitor",
#         "category": "Electronics",
#         "price": 12000,
#         "stock": 6            
#     },
#     107: {
#         "name": "USB",
#         "category": "Accessories",
#         "price": 500,
#         "stock": 30

#     },
#     108: {
#         "name": "Keyboard",
#         "category": "Accessories",
#         "price": 70000,
#         "stock": 5
#     },
# }  

# category_value = {}
# highest_value =()
# most_valuable = ""

# # display all products and inventory value
# for pid, data in products.items():
#     value = data["price"] *data["stock"]

#     print("\nProducts ID:",pid)
#     print("name",data["name"])
#     print("Category:", data["category"])
#     print("price:", data["price"])
#     print("Inventory value:", value)

# #Additional condition
# if data["stock"] == 0:
#     print("Status: out of stock")
# elif data["stock"] < 5:
#     print("Status: Critical Stock")
# else:
#     print("Status:Available")

# # Stock below 10
# if data["stock"] < 10:
#     print("Low stock products:",data["name"])

# #price greater than 15000
# if data["price"] > 15000:
#     print("price above 15000:", data["name"])



#4.Shoping Card and Customer Billing System
#Create a nested dictionary containing at least 5 customers.

customers = {
    1: {
        "name": "bhakti",
        "city": "Pune",
        "products": {
            "Laptop": {"price": 50000, "quantity": 1},
            "Mouse": {"price": 500, "quantity": 2}
        }
    },
    2: {
        "name": "dhanshree",
        "city": "Mumbai",
        "products": {
            "Mobile": {"price": 15000, "quantity": 1},
            "Headphone": {"price": 1000, "quantity": 2}
        }
    },
    3: {
        "name": "pranali",
        "city": "Nashik",
        "products": {
            "Keyboard": {"price": 2000, "quantity": 2},
            "Mouse": {"price": 500, "quantity": 1}
        }
    },
    4: {
        "name": "Sneha",
        "city": "Akola",
        "products": {
            "TV": {"price": 25000, "quantity": 1},
            "Speaker": {"price": 3000, "quantity": 1}
        }
    },
    5: {
        "name": "apurva",
        "city": "Pune",
        "products": {
            "Camera": {"price": 40000, "quantity": 1},
            "Bag": {"price": 2000, "quantity": 1}
        }
    }
}

total_revenue = 0
highest_amount = 0
highest_customer = ""

for cid, customer in customers.items():

    total = 0

    for product, details in customer["products"].items():
        total += details["price"] * details["quantity"]

    # Discount calculation
    if total < 2000:
        discount = 0
    elif total < 5000:
        discount = total * 0.05
    elif total < 10000:
        discount = total * 0.10
    else:
        discount = total * 0.15

    final_amount = total - discount

    total_revenue += final_amount

    if total > highest_amount:
        highest_amount = total
        highest_customer = customer["name"]

    print("Customer:", customer["name"])
    print("City:", customer["city"])
    print("Total Purchase:", total)
    print("Discount:", discount)
    print("Final Payable Amount:", final_amount)

    print("Highest Spending Customer:", highest_customer)
    print("Highest Purchase Amount:", highest_amount)
    print("Total Revenue:", total_revenue)



    leads = {
    1: {
        "name": "bhakti", 
        "course": "Python", "source": "Website", "counselor": "apurva", "status": "Converted"
        },
    2: {
        "name": "Pranali", 
        "course": "Data Science", "source": "Facebook", "counselor": "Neha", "status": "Interested"
        },
    3: {
        "name": "apurva", 
        "course": "Python", "source": "Instagram", "counselor": "apurva", "status": "Converted"
        },
    4: {
        "name": "Sneha", 
        "course": "Java", "source": "Referral", "counselor": "Pooja", "status": "New"
        },
    5: {
        "name": "Neha", 
        "course": "Data Science", "source": "Website", "counselor": "Neha", "status": "Converted"
        },
    6: {
        "name": "Rohit", 
        "course": "Java", "source": "Facebook", "counselor": "Pooja", "status": "Contacted"
        },
    7: {
        "name": "Pooja", 
        "course": "Python", "source": "Referral", "counselor": "Apurva", "status": "Converted"
        },
    8: {
        "name": "Kartik", 
        "course": "Data Science", "source": "Instagram", "counselor": "Neha", "status": "Not Interested"
        },
    9: {
        "name": "Anjali", 
        "course": "Java", "source": "Website", "counselor": "Pooja", "status": "Converted"
        },
    10: {
        "name": "Sayali", 
        "course": "Python", "source": "Facebook", "counselor": "apurva", "status": "New"
        }
}

# 1. Display all leads
print("ALL STUDENT LEADS")
for id, details in leads.items():
    print(id, details)

# 2. Count total leads for each status
status_count = {
    "New": 0,
    "Contacted": 0,
    "Interested": 0,
    "Converted": 0,
    "Not Interested": 0
}

for details in leads.values():
    status = details["status"]
    status_count[status] += 1

print("\nSTATUS WISE LEADS")
for status, count in status_count.items():
    print(status, ":", count)

# 3. Calculate conversion percentage
total_leads = len(leads)
converted = status_count["Converted"]

percentage = (converted / total_leads) * 100

print("\nConversion Percentage:", percentage, "%")
# 4. Find counselor with highest converted leads
counselor_count = {}

for details in leads.values():
    if details["status"] == "Converted":
        counselor = details["counselor"]

        if counselor not in counselor_count:
            counselor_count[counselor] = 0

        counselor_count[counselor] += 1

print("\nCOUNSELOR WISE CONVERTED LEADS")

for counselor, count in counselor_count.items():
    print(counselor, ":", count)

best_counselor = max(counselor_count, key=counselor_count.get)

print("Best Counselor:", best_counselor)






           
       
           