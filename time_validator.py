from datetime import datetime

def parse_and_inspect_date(date_str):
    try:
        # Cố gắng ép kiểu chuỗi thành ngày tháng thực tế
        valid_date = datetime.strptime(date_str, "%Y-%m-%d")
        return True, valid_date
        
    except ValueError:
        # Bẫy lỗi: Bắt các trường hợp ngày sai logic (như 31/06)
        # Tạo chuỗi báo lỗi giống hệt với output kỳ vọng của đề bài
        error_msg = f"Định dạng ngày upload '{date_str}' không tồn tại"
        return False, error_msg