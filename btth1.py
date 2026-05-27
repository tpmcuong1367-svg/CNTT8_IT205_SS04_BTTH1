first_money = int(input("Nhập số tiền ban đầu: "))

while first_money < 0:
    first_money = int(input("Nhập lại, số tiền phải lớn hơn hoặc bằng 0Vnd: "))



last_money = 0
if first_money > 500000:
    last_money = first_money * 0.9
    print("Số tiền được giảm giá: ",first_money * 0.1)
    print("Số tiền cần trả: ",last_money,)
    
else:
    last_money = first_money
    print("Số tiền cần trả: ",last_money,"Vnd")
    
    
    
