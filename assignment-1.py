import datetime

current_year = datetime.date.today().year

name="John"
age=20
height=5.6
is_student=True

print(name, type(name))
print(age, type(age))
print(height, type(height))
print(is_student, type(is_student))

############

name_input=input("What is your name? ")
age_input=current_year-int(input("What year were you born? "))

print(f"Hi {name_input}! You are approximately {age_input} years old!")

#############

num1=float(input("Enter a number: "))
num2=float(input("Enter another number: "))
print(f"{num1} x {num2} = {num1 * num2}")

#############

item="Python textbook"
price=29.99
quantity=2

print(f'''===========================
        RECEIPT
===========================
Item:      {item}
Price:     ${price}
Quantity:  {quantity}
---------------------------
Total:     ${price * quantity}
===========================
''')

#############

name_2=input("What is your full name? ")
age_2=current_year-int(input("What year were you born? "))
hometown=input("Where is your hometown? ")
hobby=input("What is your favorite hobby? ")
fun_fact=input("What is a fun fact about yourself? ")

print(f'''╔══════════════════════════════╗
      PROFILE: {name_2}
╚══════════════════════════════╝
Hometown:   {hometown}
Hobby:      {hobby}
Fun fact:   {fun_fact}
Age:        {age_2}
''')
