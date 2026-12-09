data = "bhakti@1234bhujade#02"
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




