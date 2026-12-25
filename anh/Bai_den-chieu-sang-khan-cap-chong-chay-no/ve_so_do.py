import os, sys
OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(OUT)), "tools"))
from mau_anh import doc_ky_hieu, luu

if __name__ == "__main__":
    luu(doc_ky_hieu(
        [["Zone 0", "Khí cháy có mặt liên tục hoặc rất lâu"],
         ["Zone 1", "Khí có thể xuất hiện lúc máy chạy bình thường"],
         ["Zone 2", "Khí chỉ xuất hiện hiếm và ngắn"],
         ["Nhóm khí IIA, IIB, IIC", "IIC khắt khe nhất, đèn IIC dùng được ở khu IIA, IIB"],
         ["Cấp nhiệt độ T1-T6", "Từ 450°C đến 85°C, phải dưới điểm tự bốc cháy của chất"]],
        "Đọc nhãn Ex: khớp vùng, nhóm khí và cấp nhiệt độ", rong_o=0.35),
        OUT, "so-do-phan-vung-zone-doc-nhan-ex.jpg")
