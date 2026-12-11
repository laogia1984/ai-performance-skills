---
name: vong-tu-cai-thien-skill
description: Dùng khi muốn cải thiện một skill, công cụ hoặc tệp hướng dẫn (AGENTS.md, CLAUDE.md) của agent bằng số đo thật: gom bộ việc mẫu có phần giấu kín, cho agent đọc nhật ký lần chạy hỏng để đề xuất sửa, chạy lại và chỉ nhận bản sửa không làm tụt phần nào. Người dùng luôn giữ bộ chấm.
---

# Vòng tự cải thiện skill

Vòng lặp 4 bước để agent tự đề xuất sửa skill của chính nó mà không "học tủ" và không gian lận bộ chấm.
Không sửa mô hình: chỉ sửa cái khung quanh mô hình (skill, công cụ, tệp hướng dẫn).

## Khi nào dùng
- Một skill/agent chạy được nhưng hay hỏng ở vài kiểu việc lặp lại.
- Muốn biết một bản sửa có thật sự tốt hơn hay chỉ tốt hơn ở vài ví dụ.

## Bước 0: chuẩn bị (người dùng làm, agent không được sửa)
1. Thư mục làm việc:
   ```
   vong/
     viec/luyen/      # việc agent được xem
     viec/giau/       # việc giấu kín, agent KHÔNG được đọc khi đề xuất sửa
     cham/            # bộ chấm: tiêu chí hoặc script chấm (chỉ người dùng sửa)
     nhat-ky/         # log mỗi lần chạy
     ban-sua/         # các bản skill đề xuất, đánh số v1, v2...
     ket-qua.md       # bảng điểm từng vòng
   ```
2. Sao lưu bản skill hiện tại thành `ban-sua/v0/`.

## Bước 1: gom bộ việc mẫu
- Gom càng nhiều càng tốt, ít nhất vài chục việc thật (đầu vào + kết quả mong đợi hoặc tiêu chí đạt). Mẫu: `templates/viec-mau.md`.
- Chia ngẫu nhiên khoảng 70% vào `viec/luyen/`, 30% vào `viec/giau/`.
- Phần giấu kín không bao giờ đưa vào ngữ cảnh của agent khi nó đề xuất sửa.

## Bước 2: đọc nhật ký lỗi, đề xuất sửa
- Chạy skill hiện tại trên `viec/luyen/`, lưu log từng việc vào `nhat-ky/`.
- Agent chỉ đọc log các lần HỎNG ở phần luyện, rồi đề xuất sửa skill, công cụ hoặc tệp hướng dẫn (AGENTS.md, CLAUDE.md).
- Mỗi đề xuất ghi rõ: lỗi gốc là gì (trích log), sửa chỗ nào, vì sao. Lưu thành bản mới `ban-sua/vN/`, không ghi đè bản cũ.
- Mỗi vòng chỉ sửa một nhóm lỗi, để biết thay đổi nào gây ra kết quả.

## Bước 3: chạy lại cả hai phần, áp luật nhận
- Chạy bản mới trên CẢ `viec/luyen/` và `viec/giau/`, mỗi phần vài lần (ít nhất 3) vì kết quả agent dao động.
- Chấm bằng bộ chấm trong `cham/`, ghi điểm trung bình vào `ket-qua.md` (mẫu: `templates/ket-qua.md`).
- **Luật nhận:** chỉ giữ bản sửa khi điểm tăng ở ít nhất một phần và KHÔNG tụt ở phần nào. Tăng ở phần luyện mà tụt ở phần giấu là học tủ: loại.
- Bản bị loại vẫn giữ trong `ban-sua/` kèm lý do, để vòng sau không đề xuất lại.

## Bước 4: người dùng giữ bộ chấm
- Agent không bao giờ được sửa, đọc để lách, hoặc đề xuất thay đổi `cham/` và `viec/giau/`.
- Nếu bộ chấm thiếu sót, agent chỉ được ghi nhận xét vào `ket-qua.md`; người dùng tự quyết sửa.
- Thỉnh thoảng người dùng tự xem vài kết quả "đạt" để chắc bộ chấm không bị qua mặt.

## Giới hạn cần biết
- Vòng lặp chỉ tốt bằng bộ việc mẫu: bộ việc hẹp thì cải thiện cũng hẹp.
- Có trần: không vượt được giới hạn của chính mô hình.
- Đặt giới hạn số vòng (ví dụ 5) và số lần gọi công cụ mỗi vòng để không chạy vô tận.
- Không chạy script lạ do agent tự viết nếu chưa đọc qua.

## Cách bắt đầu nhanh
Nói với agent: "Dùng skill vòng tự cải thiện skill cho skill <tên>. Bộ việc ở vong/viec. Chạy 1 vòng, báo bảng điểm và đề xuất, chưa nhận bản nào khi tôi chưa xem."
