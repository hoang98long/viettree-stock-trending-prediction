import pandas as pd
from vnstock import Quote

# Danh sách các mã cổ phiếu chứng khoán cần lấy
symbols = ['SSI', 'VCI', 'HCM', 'MBS', 'BSI']

# Tạo một DataFrame rỗng để chứa toàn bộ dữ liệu
all_data = pd.DataFrame()

print("Đang lấy dữ liệu 5 phiên giao dịch gần nhất...\n")
print("-" * 65)

# Lặp qua từng mã cổ phiếu để kéo dữ liệu
for symbol in symbols:
    try:
        # Khởi tạo đối tượng Quote cho từng mã cổ phiếu
        # Bạn có thể thêm tham số source='VCI' hoặc 'KBS' nếu muốn đổi nguồn cấp dữ liệu
        quote = Quote(symbol=symbol)

        # Lấy 5 phiên giao dịch gần nhất bằng tham số length='5', interval='1D' (1 ngày)
        df = quote.history(length='10', interval='D')

        if df is not None and not df.empty:
            # Thêm cột mã cổ phiếu (ticker) vào đầu DataFrame để dễ phân biệt khi gộp
            df.insert(0, 'ticker', symbol)
            all_data = pd.concat([all_data, df], ignore_index=True)
        else:
            print(f"Không có dữ liệu cho {symbol}.")

    except Exception as e:
        print(f"Lỗi khi lấy dữ liệu mã {symbol}: {e}")

# In kết quả
if not all_data.empty:
    print(all_data.to_string(index=False))
else:
    print("Không thu thập được dữ liệu nào.")