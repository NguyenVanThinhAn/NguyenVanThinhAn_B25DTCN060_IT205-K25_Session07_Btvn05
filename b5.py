raw_batch = " LAP-VN-23-001 ; mou-us-24-012 ; KEY-vn-23-abc ; lap-JP-22-045 ; MOn-vn-24-099 " 
valid_batch = []
product_list = {"LAP":"LAPTOP", "MOU":"MOUSE", "KEY":"KEYBOARD", "MON":"MONITOR"}
region_list = {"VN":"VN", "JP":"JP", "US":"US"}
running = True

while running:
    select = input("""
===== HỆ THỐNG GIẢI MÃ DỮ LIỆU KHO HÀNG =====
1. Hiển thị chuỗi mã vạch gốc
2. Giải mã, làm sạch và in báo cáo kiểm kê
3. Tra cứu nhanh theo đuôi Serial
4. Thoát chương trình
Nhập lựa chọn của bạn (1-4): """)
    
    match select:
        case "1":
            print(raw_batch)
            
        case "2":
            batchs = raw_batch.split(";")
            valid_batch = []
            
            X_hop_le = 0
            Y_tong_so = 0
            
            print("\nMÃ SP | XUẤT XỨ | NĂM SX | SERIAL | TRẠNG THÁI")
            print("-" * 60)

            if len(batchs) > 0:
                for i, v in enumerate(batchs):
                    v = v.upper().strip()
                    if not v:
                        continue
                        
                    Y_tong_so += 1
                    product_data = v.split("-")
                    
                    for idx, val in enumerate(product_data):
                        product_data[idx] = product_data[idx].strip()

                    if product_data[3].isdigit():
                        trang_thai = "Pass"
                        X_hop_le += 1
                        valid_batch.append(product_data)
                    else:
                        trang_thai = "Lỗi Serial - Reject"
                    
                    ma_sp_chuan = f"{product_data[0]}-{product_data[1]}-{product_data[2]}-{product_data[3]}"
                    
                    print(f"{ma_sp_chuan} | {product_data[1]} | 20{product_data[2]} | {product_data[3]} | {trang_thai}")
            
            print("-" * 60)
            print(f"Đã giải mã thành công {X_hop_le} sản phẩm hợp lệ / Tổng số {Y_tong_so} sản phẩm.")
        
        case "3":
            serial_input = input("Nhập 2 số cuối của Serial mà bạn muốn tìm: ").strip()
            isFound = False
            
            for batch in valid_batch:
                if batch[3][-2:] == serial_input:
                    ma_sp_chuan = f"{batch[0]}-{batch[1]}-{batch[2]}-{batch[3]}"
                    print(f"Tìm thấy: {ma_sp_chuan} | XUẤT XỨ: {batch[1]} | NĂM SX: 20{batch[2]} | SERIAL: {batch[3]} | Pass")
                    isFound = True
                    
            if not isFound:
                print("Không tìm thấy sản phẩm phù hợp!")
                
        case "4":
            print("Đóng ca kiểm kho. Chào tạo biệt!")
            running = False
            
        case _:
            print("Chức năng không tồn tại, vui lòng nhập số từ 1-4!")