car_items = [{'id': int, 'type': str, 'owner': str} 

]

while True:
    print("========================================")
    print("     QUẢN LÝ BÃI XE - SMART PARKING     ")
    print("========================================")
    print("1. Thêm xe mới vào bãi")
    print("2. Hiển thị danh sách xe trong bãi")
    print("3. Xóa xe khỏi bãi(khi xe ra)")
    print("4. Thoát chương trình")
    print("========================================")
    user_choice = input("Nhập lựa chọn(1-4): ")
    
    if user_choice == "4" :
        print("Thoát chương trình..")
        break
    
    if user_choice == "1" :
        print("Thêm xe mới vào bãi")
        
    elif user_choice == "2" :
        print("Hiển thị danh sách xe trong bãi")
        
    elif user_choice == "3" :
        print("Xóa xe khỏi bãi(khi xe ra)")
      
    else :
        print("Nhập lựa chọn sai.Vui lòng nhập lại")
        continue
    
    
int_id = 0
str_type = 0
str_owner = 0

header = (f"{'ID': <3} | {'Loai xe': <7} | {'Chu xe':7}")
print(header)
print("-" * len(header))
for index, item in enumerate(car_items, start=1):
    int_id = item["id"]
    str_type = item["type"]
    str_owner = item["owner"]
        
print(f"{'1': <3} | {'Xe may': <7} | {'Nguyen Van A':7}") 
print(f"{'2': <3} | {'O to': <7} | {'Tran Van B':7}")

print("-" * len(header))   
    
          
        
     
    