#1
x = 12 
y = 5
z = 2.5

pirveli = x + y
meore = y * z
print("ჯამი არის " + str(pirveli))
print("ნამრავლი არის " + str(meore))
#2
total_seconds = 4500 
minutes = total_seconds // 60
seconds = total_seconds // 60 % 1

print (str(total_seconds) + "არის " + str(minutes) + "წუთი და რჩება " + str(seconds) + "წამი")
#3
number_3 = 3
print(number_3)
number_3 = 3 ** 3
print(number_3)
number_3 = number_3 - 5
print(number_3)
print(type(number_3))
#4
score = 78
is_passed = True
if score >= 50:
    score = 50
#5
item_name = "ყავა"
price = 4.50
quantity = 3
total_cost = 4.50 * 3
if total_cost > 10:
    has_discount = True
print(item_name + " " + str(price) + " " + str(quantity) + " " + str(total_cost))
#boss level
print("    " + "*" * 1)
print("  " + "*" * 5)
print("*" * 9)
#boss level 2
print("  " + "*" * 1 + " " "*" * 1)
print("*" * 1 + "'HELLO'" "*" * 1)