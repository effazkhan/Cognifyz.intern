print("---SIMPLE CALCULATOR---")
print("1.Addition")
print("2.Subtraction")
print("3.Multiplication")
print("4.Division")
print("5.modulus")

choice=int(input("Enter your choice(1/2/3/4/5):"))
num1=float(input("Enter first number:"))
num2=float(input("Ener second number:"))
 
if choice == 1:
    print(f"{num1}+{num2}={num1+num2}")

elif choice == 2:
    print(f"{num1}-{num2}={num1-num2}")
    
elif choice == 3:
    print(f"{num1}*{num2}={num1*num2}")
    
elif choice == 4:
    print(f"{num1}/{num2}={num1/num2}")
    
elif choice == 5:
    print(f"{num1}%{num2}={num1%num2}")    
    
else:
    print("Invalid choice!")    