# 📦 Máy Bán Hàng Quản Lý Tồn Kho (Inventory Vending Machine)

Dự án môn học của **Nhóm 1**, xây dựng hệ thống mô phỏng máy bán hàng tự động có quản lý tồn kho theo thời gian thực bằng **Python**.

## Mục tiêu đề tài

Khác với máy bán hàng cơ bản chỉ xử lý thanh toán, hệ thống này quản lý đồng thời trạng thái nhiều sản phẩm (tên, giá bán, số lượng tồn kho) và số dư của người dùng, đảm bảo dữ liệu luôn chính xác sau mỗi giao dịch.

## Yêu cầu chức năng

1. **Khởi tạo danh mục sản phẩm:** Tạo ít nhất 3 sản phẩm ban đầu, mỗi sản phẩm gồm *tên*, *giá bán* và *số lượng tồn kho*.
2. **Hiển thị menu:** Hiển thị danh sách sản phẩm kèm giá bán và số lượng còn lại cho người dùng.
3. **Kiểm tra điều kiện mua hàng:** Khi chọn mua, kiểm tra đồng thời hai điều kiện: sản phẩm còn hàng (`stock > 0`) và số dư người dùng đủ thanh toán (`balance >= price`).
4. **Cập nhật khi giao dịch thành công:** Trừ tiền của người dùng, giảm số lượng tồn kho của sản phẩm đi `1` và thông báo giao dịch thành công.
5. **Xử lý lỗi giao dịch:** Thông báo rõ lý do khi sản phẩm hết hàng hoặc người dùng không đủ tiền.
6. **Cập nhật menu liên tục:** Làm mới menu sau mỗi lần mua để phản ánh đúng số lượng tồn kho hiện tại.

## Cấu trúc thư mục dự án

```text
vending-machine-inventory/
├── main.py          # Điểm khởi chạy chương trình và vòng lặp giao diện CLI
├── vending.py       # Logic quản lý sản phẩm, số dư và xử lý giao dịch
└── README.md        # Tài liệu hướng dẫn dự án
