#1)
my_own_list = [
    "LOMI",  # 0
    "vashli",  # 1
    "msxali",  # 2
    "atami",  # 3
    15,  # 4
    True,  # 5
    22.2,  # 6
]
list_1 = my_own_list[0 : 5]
list_2 = my_own_list[3 : 6 : 2]
print(list_1)
print(list_2)
#2)
for i in range(2001):
    my_own_list.append(i)
print(my_own_list)
#3)
def lion():
    list = []
    for i in range(5001):
        list.append(i)
    print(list)
lion()