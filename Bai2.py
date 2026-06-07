# # Danh sách thuốc ngày hôm qua (Lịch sử bệnh án cần giữ nguyên)
# yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]

# # Hàm tạo và cập nhật đơn thuốc cho ngày mới
# def update_prescription(old_prescription):
#     # Lập trình viên cố gắng sao chép đơn thuốc sang ngày mới
#     new_prescription = old_prescription
#     # Cố gắng đổi tên thuốc ở vị trí đầu tiên (index 0) từ Panadol thành Paracetamol
#     new_prescription[0].replace("Panadol", "Paracetamol")
#     # Thêm thuốc mới cho ngày hôm nay
#     new_prescription.append("Oresol")
#     return new_prescription
    
# # Hệ thống chạy cấp thuốc cho ngày hôm nay
# today_prescription = update_prescription(yesterday_prescription)
# print("Đơn thuốc hôm qua:", yesterday_prescription)
# print("Đơn thuốc hôm nay:", today_prescription)

"""
Tại sao dòng lệnh new_prescription.append("Oresol") lại làm thay đổi cả biến yesterday_prescription nằm tít ở ngoài hàm? : vì yesterday_prescription ở ngoài hàm là biến toàn cục 
Giải thích bản chất của phép gán new_prescription = old_prescription : đó là gán tham số của hàm cho biến toàn cục bên ngoài , điều này giống như 1 biến coppy list gốc
Để thực sự tạo ra một "bản sao" (copy) độc lập của List mà không ảnh hưởng đến List gốc, ta có thể dùng những cách nào trong Python? : cách 1 là gán list gốc với 1 biến mới , sau đó thực thi câu lệnh trong biến coppy đó , t2 là thực hiện các câu lệnh vào tham số của hàm , nhưng tham số không gán với list góc trong hàm
Tại sao lệnh new_prescription[0].replace("Panadol", "Paracetamol") không có tác dụng : vì  new_prescription[0] == ""Panadol" và tính bất biến của str nên không có tác dụng 
Cần sửa lại cú pháp ở câu 3 như thế nào để phần tử ở vị trí index 0 của danh sách thực sự được cập nhật thành tên thuốc mới : new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")
"""


yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]
def update_prescription(old_prescription):
    new_prescription = old_prescription.copy()
    new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")
    new_prescription.append("Oresol")
    return new_prescription

today_prescription = update_prescription(yesterday_prescription)
print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)