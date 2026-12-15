print("Welcome to the weekly step tracker! ")

steps= int(input("Enter your step goal. "))
total=0
days_reached = 0

for i in range(1,8):
    daily_steps = int(input(f"How many steps did you walk on Day{i}?"))
    if daily_steps>=steps:
        days_reached = days_reached + 1

        print(f"Goal achieved on Day {i}")

    total = total + daily_steps
   
print("--- Weekly Step Summary ---")
print("your total step",total)
average= total/7
print("Your average:", average)
print("Days you reached your goal:", days_reached)


    