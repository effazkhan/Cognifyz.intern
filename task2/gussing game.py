import random

sec_num=random.randint(1,100)
attempts =0

while True:
    guess=int(input("enter your guess(1-100)"))
    attempts +=1 
    
    if guess < sec_num:
        print("Too low! Try again.")
        
    elif guess > sec_num:
        print("Too high! Try again.")     
    else:
        print(f"congragulaton! You guess the number {sec_num} in {attempts} attempts.")    