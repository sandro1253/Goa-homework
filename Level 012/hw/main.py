my_age = 14
string = 1
while string <= my_age:
    print(string)
    string = string + 1

password = 2012
user_password = int(input("შეიტანე შენი პაროლი "))
while user_password != password:
    print("არასწორი პაროლია")
    user_password = int(input("თავიდან შეიტანე პაროლი "))
print("პაროლი სწორია")
