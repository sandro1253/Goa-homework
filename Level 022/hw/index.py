food_list = [
    "პური"
    "ხინკალი"
    "სალათი"]
name_list = ["გიორგი" , "ნიკოლოზი"]
def food_by_name(food_list , name_list):
    for i in name_list:
        if i == "ლუკა":
            return True
    return False
print(food_by_name(food_list , name_list))

    