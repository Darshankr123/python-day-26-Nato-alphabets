# regular approach

# numbers = [1,2,3]
# new_list = []
# for num in numbers:
#     new_list.append(num+1)
#
# print(new_list)

# using list comprehension

# numbers = [1,2,3]
# new_list = [item*3 for item in numbers]
# print(new_list)
#
# name = "Angela"
# new_name_list = [char for char in name]
# print(new_name_list)
#
# new_range_exe = [item*2 for item in range(1,5)]
# print(new_range_exe)

# conditional list comprehension

# names = ['Alex',"Beth","Caroline","Dave","Eleanor","Freddie"]
#
# len_names_4 = [name for name in names if len(name)<5]

# print(len_names_4)

# len_names_5_upper = [name.upper() for name in names if len(name)>5]
# print(len_names_5_upper)

# DICTIONARY COMPREHENSION

# import random
# names = ['Alex',"Beth","Caroline","Dave","Eleanor","Freddie"]
#
# new_names_dict = {student:random.randint(10,100) for student in names}

# print(new_names_dict)

# passed_students = {student:score for (student,score,) in new_names_dict.items() if score>50}
# print(passed_students)

# sentence = "What is the Airspeed Velocity of an Unladen Swallow?"
# data = sentence.split(" ")
#
# result = {key:len(key) for key in data }
#
# print(result)
#
# weather_c = {"Monday": 12, "Tuesday": 14, "Wednesday": 15, "Thursday": 14, "Friday": 21, "Saturday": 22, "Sunday": 24}
#
#
# weather_f = {key:(value * 9/5) + 32 for (key,value) in weather_c.items()}
#
# print(weather_f)

import pandas

student_dict = {
    "student":["Angela","James","Lily"],
    "score":[56,76,98]
}

student_df = pandas.DataFrame(student_dict)

for(index,row) in student_df.iterrows():
    # print(index)
    print(row.score)