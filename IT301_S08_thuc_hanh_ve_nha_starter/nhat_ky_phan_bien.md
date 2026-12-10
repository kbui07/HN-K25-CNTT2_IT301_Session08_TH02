
# Nhật ký giữ – sửa – loại bỏ (Phần C, Mức AI: AI-2)

Họ tên: Bùi Trung Kiên
Mã sinh viên: B25DTCN105

| Hàm | Trường hợp biên em thử | Test em viết | Kết quả với bản AI | Quyết định | Dòng gây lỗi và cách sửa | Kết quả sau khi sửa |
|---|---|---|---|---|---|---|
| remove_all | Hai node cần xóa nằm liên tiếp ở cuối danh sách | test_em_remove_all_consecutive_and_tail | Đỏ: chỉ xóa được 1 node | Sửa | Không tăng prev sau khi xóa và cập nhật tail khi xóa node cuối | Xanh |
| count_with_prefix | Không có mã nào có tiền tố cần tìm | test_em_count_with_prefix_no_match | Xanh | Giữ | Không phát hiện lỗi, giữ nguyên cách duyệt và đếm | Xanh |
| oldest | Bảng tin rỗng | test_em_oldest_empty | Đỏ: AttributeError do tail bằng None | Sửa | Kiểm tra tail is None trước khi truy cập tail.value | Xanh |

Kết quả cuối cùng của python -m pytest -q test_ai_bang_tin.py:
8 passed

## Vì sao 4 test AI viết sẵn đều xanh mà module vẫn sai?

Vì 4 test ban đầu chưa kiểm tra đầy đủ các trường hợp biên như xóa các node trùng liên tiếp và lấy thông báo cũ nhất khi bảng tin rỗng. Do đó, code vẫn có lỗi dù các test có sẵn đều vượt qua.

## Nếu em dùng AI trong phần này

- Câu lệnh: Kiểm tra ba hàm remove_all, count_with_prefix và oldest. Tìm lỗi ở các trường hợp biên và viết test để kiểm tra.

- Chỗ không đồng ý và bằng chứng: Em không đồng ý với nhận định code đã chạy test đều xanh nên không có lỗi. Test tự viết cho thấy remove_all bỏ sót node trùng liên tiếp và oldest lỗi khi bảng tin rỗng.
