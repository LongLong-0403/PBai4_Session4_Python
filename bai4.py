count = 0 
number_lucky = 19 

while True : 
    guest_number = int(input("Nhập số dự đoán:"))
    if(guest_number<number_lucky): 
        print("số của bạn nhỏ hơn số may mắn")
        count+=1 
        print(count)
    elif(guest_number>number_lucky):
        print("số của bạn lớn hơn số may mắn")
        count+=1 
        print(count)
    else:
        print("Chúc mừng bạn đã đoán đúng")
        break 
    if(count == 5): 
        print("Bạn là con gà")
        break   


    