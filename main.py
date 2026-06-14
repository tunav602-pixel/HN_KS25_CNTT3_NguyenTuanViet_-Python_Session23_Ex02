import time_validator # Gây ô nhiễm không gian tên (Name collision)
# Việc sử dụng import * sẽ kéo hết tất cả các class của thư viện datetime vào gây tốn dung lượng * => datetime
import io_helper
import disk_manager

# Danh sách tệp tin truyền về từ phòng hậu kỳ
raw_files = [
    {"filename": "pod_ep1.mp3", "size_bytes": 4500, "duration_sec": 180, "upload_at": "2026-06-10"}, # Hợp lệ
    {"filename": "movie_trailer.mp4", "size_bytes": 105000, "duration_sec": 145, "upload_at": "2026-06-31"}, # Sai ngày (Tháng 6 chỉ có 30 ngày -> ValueError)
    {"filename": "clip_short.mp4", "size_bytes": 8200, "duration_sec": 15, "upload_at": "2026-05-15"} # Hợp lệ
]
# Tạo thư mục an toàn, bên ngoài vòng lặp để exist
file = 'media_vault'
io_helper.safe_create_dir(file)

print("======== HỆ THỐNG QUẢN LÝ LƯU TRỮ RIKKEI MEDIA ======")
print("[SYSTEM] Kiểm tra hạ tầng lưu trữ... Hoàn tất.")
print("-" * 75)

# Biến đếm số file xử lý thành công
success_count = 0

# 2. Xử lý dữ liệu với tên biến rõ ràng
for file_data in raw_files:
    filename = file_data['filename']
    size_bytes = file_data['size_bytes']
    upload_at = file_data['upload_at']
    
    print(f"[TỆP TIN: {filename}]")
    
    # Gọi module kiểm tra thời gian
    is_valid_date, date_result = time_validator.parse_and_inspect_date(upload_at)
    
    if is_valid_date:
        # Nếu ngày hợp lệ -> Tính block bộ nhớ
        blocks = disk_manager.calculate_disk_blocks(size_bytes, 4096)
        
        # Phân loại thư mục dựa trên đuôi file (.mp3 -> audio, .mp4 -> video)
        folder = 'audio' if filename.endswith('.mp3') else 'video'
        
        # In ra định dạng với dấu phẩy ngăn cách hàng nghìn (VD: 4,500)
        print(f" + Dung lượng thực tế: {size_bytes:,} Bytes")
        print(f" + Số khối phân vùng (4KB Block): {blocks} Blocks")
        print(f" + Trạng thái phân loại: 🟢 HỢP LỆ (Lưu trữ vào thư mục '{folder}')\n")
        
        success_count += 1
    else:
        # Nếu ngày sai -> date_result chính là câu báo lỗi từ module trả về
        print(f" + Trạng thái phân loại: 🔴 THẤT BẠI (Lỗi: {date_result})\n")

# In tổng kết
print("========================================================")
print(f"TIẾN ĐỘ QUÉT: Hoàn thành xử lý {success_count}/{len(raw_files)} tệp tin thành công. Hệ thống ổn định.")