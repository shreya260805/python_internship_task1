#Use for loop to print numbers 1–100.
for i in range(1, 101):
    print(i)
print("complete of for loop")
#Use while loop for countdown timer.
import time
count = 10   # starting number
while count > 0:
    print(count)
    time.sleep(1)  # wait for 1 second
    count -= 1
print("Time's up!")
print("complete of while loop")
#Implement break and continue
#break
for i in range(1, 11):
    if i == 5:
        break
    print(i)
print("complete of break")
#continue
for i in range(1, 11):
    if i == 5:
        continue
    print(i)
print("complete of continue")
#Iterate over string characters.
text = "Python"
for ch in text:
    print(ch)
#Generate multiplication table.
num = int(input("Enter a number: "))

for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")
#Use range with steps
for i in range(2, 21, 2):
    print(i)
#combine loop with condition
#Print even and odd numbers
for i in range(1, 11):
    if i % 2 == 0:
        print(i, "is Even")
    else:
        print(i, "is Odd")
#real world example
# 1. FOR LOOP – Student roll numbers
print("Student Roll Numbers:")
for roll in range(1, 6):
    print("Roll No:", roll)

# 2. WHILE LOOP – Mobile battery countdown
print("\nMobile Battery Percentage:")
battery = 100
while battery >= 0:
    print("Battery:", battery, "%")
    battery -= 25

# 3. NESTED LOOP – Classroom seating arrangement
print("\nClassroom Seating (Rows x Seats):")
for row in range(1, 4):
    for seat in range(1, 5):
        print(f"R{row}S{seat}", end="  ")
    print()

# 4. LOOP WITH CONDITION – Office attendance check
print("\nEmployees Present (Even ID numbers):")
for emp_id in range(1, 11):
    if emp_id % 2 == 0:
        print("Employee ID:", emp_id)

# 5. BREAK – ATM balance check
print("\nATM Withdrawal:")
balance = 5000
for amount in [1000, 2000, 3000]:
    if amount > balance:
        print("Insufficient Balance!")
        break
    print("Withdrawn:", amount)

# 6. CONTINUE – Skipping damaged products
print("\nProduct Quality Check:")
for product in range(1, 6):
    if product == 3:
        continue
    print("Product", product, "Approved")







