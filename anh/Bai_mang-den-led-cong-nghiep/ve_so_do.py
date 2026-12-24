import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
import mau_anh as m
OUT = os.path.dirname(os.path.abspath(__file__))
fig = m.bang_so_sanh(
    ["Tiêu chí", "Máng không kèm bóng", "Bộ máng có bóng", "Batten liền khối"],
    [["Gồm", "Thân và chóa", "Thân máng và tuýp", "Chip LED và nguồn trong thân"],
     ["Tuýp", "Mua riêng", "Kèm sẵn", "Không có tuýp để thay"],
     ["Giá tính theo", "Thân máng", "Cả bộ", "Cả bộ"],
     ["Khi hỏng", "Thay tuýp", "Thay tuýp", "Thay cả bộ"],
     ["Hợp với", "Đội đã có sẵn tuýp", "Mua một lần, lắp ngay", "Xưởng sạch, trần thấp"]],
    "Ba kiểu máng đèn LED công nghiệp")
m.luu(fig, OUT, "so-do-ba-kieu-mang-den-led.jpg")
