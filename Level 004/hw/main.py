#1
width = float(input("რა არის სიგანე "))
height = float(input("რა არის სიმაღლე "))
area = width * height
print("მართკუთხედის ფართობი არის" , area)
#2
number = int(input("რა არის შენი რიცხვი "))
if number % 2 == 0:
    print("რიცხვი ლუწია")
else:
    print("რიცხვი კენტია")
#3
age = int(input("შეიტანე შენი ასაკი "))
if age >= 18:
    print("მოგესალმებით, თქვენ სრულწლოვანი ხართ!")
else:
    print("შესვლა აკრძალულია!")
#4
temperature = int(input("შეიტანეთ მიმდინარე ტემპერატურა "))
if temperature < 0:
    print("გარეთ ყინავს, ჩაიცვი თბილად!")
elif 0 < temperature < 20:
    print("გარეთ ნორმალური ამინდია")
else:
    print("ძალიან ცხელა!")
#5
balance = 500
withdraw_amount = int(input("შეიტანე შენი თანხა "))
if withdraw_amount <= balance:
    balance = balance - withdraw_amount
    print(balance)
else:
    print("არასაკმარისი თანხა ანგარიშზე!")
#6
total_price = int(input("შეიტანე შენაძენის თანხა "))
if total_price >= 100:
    print(total_price * 0.8)
elif 100 > total_price >= 50:
    print(total_price * 0.9)
else:
    print(total_price)
#7
correct_password = "python123"
user_password = input("შეიტანე შენი პაროლი ")
if user_password == "python123":
    print("წვდომა დაშვებულია!")
else:
    print("არასწორი პაროლი!")
#8
score = int(input("შეიტანე ქულა "))
if 100 >= score >= 91:
    print("A")
elif 90 >= score >= 81:
    print("B")
elif 80 >= score >= 71:
    print("C")
elif 70 >= score >= 61:
    print("D")
elif 60 >= score >= 51:
    print("E")
else:
    print("F(ჩაიჭრა)")
#9
total_seconds = int(input("შეიტანე წამების რაოდენობა "))
minutes = total_seconds // 60
seconds = total_seconds % 60
print(minutes , " წუთი და " , seconds , " წამი")
if total_seconds > 3600:
    print("ეს უკვე ერთ საათზე მეტია!")
#10
item_name = input("პროდუქტის სახელი ")
price = float(input("ერთეოულის ფასი "))
quantity = int(input("რაოდენობა "))
total_cost = price * quantity
if total_cost > 50:
    has_discount = True
else:
    has_discount = False
print(item_name , price , quantity, total_cost, has_discount)
#boss level 1
symbol = input("მიუთითე სიმბოლო ")
print("   " , symbol)
print("  " , symbol * 3)
print(" " , symbol * 5)
print("  " , symbol * 3)
print("   " , symbol)
#boss level 2
secret_number = 7
guess = int(input("გამოიცანი ჩაფიგრებული რიცხვი 1-10-მდე "))
if guess > secret_number:
    print("შენი რიცხვი მეტია ჩაფიგრებულ რიცხვზე")
elif guess < secret_number:
    print("შენი რიცხვი ნაკლებია ჩაფიქრებულ რიცხვზე")
else:
    print("შენი რიცხვი სწორია")