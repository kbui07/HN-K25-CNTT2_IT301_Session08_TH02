"""Ba hàm tiện ích cho bảng tin, do trợ lý AI viết (Phần C, Mức AI: AI-2).

AI nhắn kèm: "Đã viết xong ba hàm, chạy test_ai_bang_tin.py đều xanh."
"""
from bang_tin import NoticeBoard


def remove_all(board, notice_id):
    """Xóa tất cả thông báo có mã notice_id."""
    removed = 0
    prev = None
    current = board.head

    while current is not None:
        if current.value == notice_id:
            if prev is None:
                board.head = current.next
            else:
                prev.next = current.next

            if current is board.tail:
                board.tail = prev

            board.size -= 1
            removed += 1

            current = current.next
        else:
            prev = current
            current = current.next

    if board.head is None:
        board.tail = None

    return removed


def count_with_prefix(board, prefix):
    """Đếm số thông báo có mã bắt đầu bằng prefix."""
    total = 0
    current = board.head

    while current is not None:
        if current.value.startswith(prefix):
            total += 1

        current = current.next

    return total


def oldest(board):
    """Trả về thông báo cũ nhất hoặc None nếu bảng tin rỗng."""
    if board.tail is None:
        return None

    return board.tail.value


if __name__ == "__main__":
    print(NoticeBoard().to_text())
