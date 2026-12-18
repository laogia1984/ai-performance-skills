#!/usr/bin/env python3
"""Tính còn hạn đổi trả hay không. Dùng: python3 tra_don.py 2026-12-10
Số ngày dưới đây là giá trị minh hoạ, hãy sửa theo chính sách của shop."""
import sys
from datetime import date

HAN_DOI_NGAY = 7  # minh hoạ

def main():
    if len(sys.argv) != 2:
        sys.exit("Dùng: python3 tra_don.py YYYY-MM-DD (ngày giao hàng)")
    giao = date.fromisoformat(sys.argv[1])
    qua = (date.today() - giao).days
    if qua < 0:
        sys.exit("Ngày giao nằm trong tương lai, kiểm tra lại.")
    con = HAN_DOI_NGAY - qua
    print(f"Đơn giao ngày {giao}, đã {qua} ngày.")
    print(f"Còn hạn đổi ({con} ngày nữa)." if con >= 0 else f"Hết hạn đổi {-con} ngày.")

if __name__ == "__main__":
    main()
