class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        self.__points = 0  
        self.points = points 
    
    @property
    def points(self):
        """Getter: Cho phép đọc điểm an toàn"""
        return self.__points

    @points.setter
    def points(self, value):
        """Setter: Kiểm duyệt dữ liệu đầu vào nghiêm ngặt"""
        if not isinstance(value, int) or value < 0:
            print("Lỗi: Dữ liệu điểm không hợp lệ! (Phải là số nguyên và >= 0)")
        else:
            self.__points = value

    def add_points(self, amount):
        if isinstance(amount, int) and amount > 0:
            self.__points += amount
        else:
            print("Lỗi: Số điểm cộng thêm không hợp lệ!")
    
    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        """Kiểm tra hóa đơn có đủ điều kiện nhận voucher không mà không cần tạo object"""
        return bill_amount >= 200000


print("--- Khởi tạo thẻ thành viên ---")
card1 = MemberCard("Le Van C", 100)
print(f"Khách hàng: {card1.customer_name} | Điểm hiện tại: {card1.points}\n")

# 1. Thử nghiệm tính năng bảo vệ dữ liệu (Setter)
print("--- Thử gán điểm sai quy định ---")
card1.points = -50
card1.points = "một trăm"
print(f"Điểm sau khi thu ngân gõ lỗi: {card1.points} (Vẫn giữ nguyên 100)\n")

# 2. Thử nghiệm hàm tiện ích kiểm tra voucher từ Class (Static Method)
print("--- Kiểm tra voucher cho khách vãng lai ---")
result = MemberCard.is_eligible_for_voucher(250000)
print(f"Hóa đơn 250k có được tặng Voucher không? {result}")
'''
1.-Sai lệch logic nghiệp vụ
  -Các hàm như add_points hoặc các tính năng trừ điểm đổi quà sau này sẽ thực hiện phép toán self.points += amount. Nếu points đang bị lưu nhầm thành một chuỗi (str)
  -Khi dữ liệu rác này được đồng bộ hoặc lưu xuống Database (SQL/NoSQL), nó sẽ làm sai lệch các báo cáo doanh thu
2.ta cần sử dụng Decorator của Python:@property (Getter): Biến một phương thức thành một "thuộc tính ảo" để người ngoài có thể đọc dữ liệu
                                      @<tên_thuộc_tính>.setter (Setter): Đây chính là bộ lọc bạn cần. Nó cho phép bạn chặn hành vi gán giá trị
3.Việc ép hàm is_eligible_for_voucher phải nhận self là một thiết kế tồi vì:
Hàm này chỉ làm một việc duy nhất là lấy số tiền hóa đơn (bill_amount) so sánh với số 200000. Nó hoàn toàn không sử dụng bất kỳ thông tin nào của đối tượng self
Muốn kiểm tra một hóa đơn vãng lai, hệ thống bắt buộc phải đi tìm hoặc khởi tạo bừa một object MemberCard thì mới gọi được hàm
4.Khi dùng @staticmethod, Python sẽ loại bỏ hoàn toàn ràng buộc về self, cho phép gọi trực tiếp qua tên Class: MemberCard.is_eligible_for_voucher(250000)
'''