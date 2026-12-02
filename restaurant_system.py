# Project Proposal: restaurant_system.
# Menu

menu = {
    'Pasta': 140,
    'Pizza': 300,
    'Chicken': 500,
    'Burger': 120,
    'Salad': 70,
    'Tea': 80,
    'Coffee': 130,
    'Juice': 75,
}

# Show menu with price
print('-' * 30)
print("Welcome to Our Restaurant!")
print("What is the Special Offer!")
print("The special offer is: if your bill is equal to or greater than")
print("1000, you will get a 20% discount!")
print("Please Create Your Account")

username = input("Enter Your Desired Username: ")
password = input("Enter Your Secret Password: ")

print("Congratulations! Your Account Has Been Created Successfully!")
print("Now, Let's Login!")

while True:
    user = input('Enter Your Username: ')
    passd = input("Enter Your Password: ")

    if user == username and passd == password:
        print("Login Successful! You're Now Accessing Our System!")
        break
    else:
        print("Oops! Invalid Username or Password. Try Again!")

print("-" * 30)
print("Today's Menu is:")
# Menu print
for item, price in menu.items():
    print(f'{item.capitalize()} Rs.{price}')
print('-' * 30)

total_amount = 0
order_list = []
while True:
    item = input("Enter the name of the item you want to order (or 'exit' to finish order): ").capitalize()
    if item.lower() == 'exit':
        break
    if item in menu:
        total_amount += menu[item]
        order_list.append(item)
        print(f"Your item: {item} has been added to your order.")
    else:
        print(f"Ordered item: {item} is not available yet!")

print('-' * 30)
print("Your order is:")
print('-' * 30)
print(f"{order_list}")
print('-' * 30)
print(f"Total amount is Rs.{total_amount}")
print('-' * 30)
if total_amount >= 1000:
    discount = total_amount * 0.20
    print(f'Your discount amount is: Rs.{discount:.2f}')
    print('-' * 30)
    total_w_dis = total_amount - discount
    print(f"Now your total bill with discount is: Rs.{total_w_dis:.2f}")
    print('-' * 30)

print("Thank You! \nPlease come again!")
print('*' * 30)