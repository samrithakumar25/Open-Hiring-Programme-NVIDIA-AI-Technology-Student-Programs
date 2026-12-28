name = "SAMRITHA K"
age = 19
cgpa = 8.5
know_python = True

print("Student Info: ")
print("Name: ",name)
print("Age: ",age)
print("CGPA: ",cgpa);
print("know python?: ",know_python)

print("\nData Types:")
print(type(name))
print(type(age))
print(type(cgpa))
print(type(know_python))

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("\nArithmetic Operations")

print("Addition:",num1+num2)
print("Subtraction:",num1-num2)
print("Multiplication:",num1*num2)

if num2 != 0:
    print("Division:",num1/num2)
else:
    print("Division is not possible")

marks = int(input("Enter your marks: "))
if marks<0 or marks>100:
    print("Invalid marks")
elif marks >= 90:
    print("Grade A")
elif marks >= 80:
    print("Grade B")
elif marks >= 70:
    print("Grade C")
elif marks >= 60:
    print("Grade D")
else:
    print("Grade F")

num = int(input("Enter a number: "))
if num <= 1:
    print(num,"is not a prime number")
else:
    is_prime = True
    for i in range(2,num):
        if num%i==0:
            is_prime = False
            break
    if is_prime:
        print(num,"is a prime number")
    else:
        print(num,"is not a prime number")

print("\nMultiplication Table")
for i in range(1,11):
    print(num,"x",i,"=",num*i)

marks = [85,75,38,90,65]

total  = sum(marks)
average = total/len(marks)

highest = max(marks)
lowest = min(marks)

passed = 0

for mark in marks:
    if mark >=40:
        passed += 1

print("Student Marks:", marks)
print("Total Marks:", total)
print("Average Marks:", average)
print("Highest Marks:", highest)
print("Lowest Marks:", lowest)
print("Number of Students Passed:", passed)
