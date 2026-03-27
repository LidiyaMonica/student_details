name = input("Enter student name: ")
marks = []
for i in range(1, 6):
    m = int(input(f"Enter marks for subject {i}: "))
    marks.append(m)

total = sum(marks)
average = total / len(marks)

if average >= 90:
    grade = "A"
elif average >= 75:
    grade = "B"
elif average >= 50:
    grade = "C"
else:
    grade = "Fail"

print("\n--- Student Result ---")
print("Name:", name)
print("Marks:", marks)
print("Total:", total)
print("Average:", average)
print("Grade:", grade)

file = open("results.txt", "a")
file.write(f"{name} - Total: {total}, Average: {average}, Grade: {grade}\n")
file.close()

print("\nResult saved successfully!")
