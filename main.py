#Check Age

studAge = int(input("Enter your age : "))

if studAge >= 10:
    if studAge <= 20:
        print("You are eligible to enroll in the class.")
    else:
        print("You are not eligible to enroll in the class as your age is above 20.")
else:
    print("You are not eligible. Age is below 10.")