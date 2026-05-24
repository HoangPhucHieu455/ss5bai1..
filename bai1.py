branch_count = int(input("Nhập số lượng chi nhánh : "))
month_count = 3
for branch in range (1,branch_count+1):
    for month in range (1,month_count+1):
        revenue = int(input(f"Nhập doanh thu : Chi nhánh {branch} - Tháng {month} : "))
print("_______Kết quả _______")
for branch in range (1,branch_count+1):
    for month in range (1,month_count+1):
        print(f"Chi nhánh {branch} - Tháng {month} : {revenue} triệu đồng")