# # QUESTION 2(i)
Student_name = input("Enter student name:")
Student_number = input("Enter student number:")
Mathematics = int(input("Mathematics:"))
Database_systems = int(input("data base systems:"))
Web_Development = int(input("web Development:"))
print(f"Student name:{student_name}")
print(f"student number:{student_number}")
print(f"mathematics:{mathematics}")
print(f"data base systems:{database_systems}")
print(f"web development:{Web_Development}")
average_mark = Mathematics+ Database_systems + Web_Development
print(f"average mark:(average)")

# QUESTION 2 (ii)
distance_travelled = int(input("Enter distance travelled:"))
fuel_used = int(input("Enter fuel used:"))
fuel_efficiency = distance_travelled / fuel_used
print(f"fuel efficiency:{fuel_efficiency}")

# QUESTION 3 (iii)
# For number range
divisable_by_3 = [n for n in range (1,51) if n%3==0]
print(divisible_by_3)

