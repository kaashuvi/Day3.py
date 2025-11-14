# Activity 1- Odd And Even
number = int(input("Enter A Number :"))
print("number is :", number)
if number%2==0:
    print("Number Is Even")
else:
    print("Number is odd")
    
    # Activity 2- BMI
    weight= int(input("Enter your weight in Kg :"))
    height= int(input("Enter Your Height In Cm : "))
    BMI = weight/(height/100)**2
    print("Your BMI Is :", BMI)
    
    if BMI<18.5:
        print("You are underweight")
    elif BMI>=18.5 and BMI<24.9:
        print("You are normal")
    elif BMI>=25 and BMI<29.9:
        print("You are overweight")
    else:
        print("You are obese")
        
    # Activity 4- Datetime
    import datetime
    current_time=datetime.datetime.now()
    print("Current time is :", current_time)
        