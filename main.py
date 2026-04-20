import pandas

data = pandas.read_csv("nato_phonetic_alphabet.csv")

# print(data)

# new_nato_dict = {row.letter:row.code for (index,row) in data.iterrows()}
#
# user_name = input("Enter your name").upper()
#
# new_list = [new_nato_dict[char] for char in user_name if char in new_nato_dict]
# print(new_list)


new_nato_dict = {row.letter:row.code for (index,row) in data.iterrows()}

user_name = input("Enter your name").upper()

result = [new_nato_dict[char] for char in user_name]
print(result)