name = input("Enter student name: ")

maths = int(input("Enter Maths marks: "))
python = int(input("Enter Python marks: "))
dbms = int(input("Enter DBMS marks: "))

total = maths + python + dbms

average = total / 3

print("-----------------------")
print("STUDENT RESULT")
print("-----------------------")

print("Name:", name)
print("Total:", total)
print("Average:", average)