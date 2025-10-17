def celsius_to_faranheit(celsius):
    return(celsius * 9/5)+32

def faranheit_to_celsius(faranheit):
    return(faranheit -32) * 5/9

temp=float(input("Enter the Temprature:"))
unit=input("Enter the unit of Temprature(C/F):")

if unit == "C":
    converted=celsius_to_faranheit(temp)
    print(f"{temp}C is {converted}F")
    
elif unit == "F":
    converted=faranheit_to_celsius(temp)    
    print(f"{temp}F is {converted}C")
else:
    print("Invalid unit!please check the unit again!")
    