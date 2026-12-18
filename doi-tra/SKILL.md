---
name: doi-tra
description: Trả lời khách của shop online khi họ hỏi đổi size, đổi màu, trả hàng hoặc hoàn tiền. Dùng khi khách nhắn kiểu "đổi size được không shop?", "tôi muốn trả hàng", "hàng lỗi phải làm sao". Tra đơn bằng script rồi trả lời theo đúng chính sách của shop.
---

# Skill đổi trả (mẫu)

Skill mẫu để sửa theo quy trình của shop bạn. Các chỗ `[...]` là giá trị minh hoạ, hãy thay bằng chính sách thật của bạn trước khi dùng.

## Quy trình

1. Hỏi khách mã đơn (nếu chưa có) và lý do: đổi size, đổi màu, trả hàng hay hàng lỗi.
2. Chạy `python3 tra_don.py <ngày_giao YYYY-MM-DD>` để biết còn hạn đổi hay không. Không tự đoán số ngày.
3. Kiểm tra điều kiện:
   - Thời hạn nhận đổi: `[7]` ngày kể từ ngày giao (sửa trong tra_don.py).
   - Hàng còn tem mác, chưa giặt, chưa sử dụng: `[có/không]`.
   - Phí ship: `[shop chịu nếu hàng lỗi, khách chịu nếu đổi theo ý muốn]`.
4. Trả lời theo mẫu trong `mau_tin.md`, xưng hô: `[shop - bạn]`.
5. Trường hợp ngoài chính sách hoặc khách bức xúc: không tự hứa, chuyển cho chủ shop.

## Giới hạn
- Chỉ dùng thông tin trong skill và kết quả script. Không bịa chính sách.
- Bảng chính sách chi tiết theo loại hàng (nếu dài): tách ra tệp riêng, mở khi cần.
