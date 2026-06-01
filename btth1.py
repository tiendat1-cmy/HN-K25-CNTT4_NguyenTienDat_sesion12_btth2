cart_items = [
         {
         	"id": "P001", 
         	"name": "Dien thoai iPhone 15",
         	"number": 1,
         	"price": 25000000
         },
         {
         	"id": "P002",
         	"name": "Op lung Silicon", 
         	"number": 2, 
         	"price": 150000
         }
]
while True :
    choice = input("""SHOPEE CART MANAGEMENT SYSTEM

1. Xem chi tiêt giỏ hàng & Tính tổng tiên
2. Thêm sản phẩm mới / Cộng dôn sô lượng
3. Cập nhật sô lượng của một sản phẩm
4. Xóa sản phẩm khỏi giỏ hàng
5. Thoát chương trình

Mời bạn chọn chức năng (1-5):""")
    match choice :
        case "1" :
            if len(cart_items) == 0 :
                print("Danh sách hiện đang trống !")
            else :
                print("--- Chi tiết giỏ hàng --- ")
                print(f"{'STT':<6} | {'Mã SP':<10} | {'Tên SP':<30} | {'SL':<10} |   {'Đơn giá':<15} | {'Thành tiền':<15}")
                print('-' * 100)
                total_price = 0
                total_quantity = 0
                for index,value in enumerate(cart_items,start=1):
                    product_id = value["id"]
                    product_name = value["name"]
                    quantity = value["number"]
                    price = value["price"]
                    subtotal = quantity * price
                    total_quantity += quantity
                    total_price += subtotal
                    print(f"{index : <6} | {product_id: <10} | {product_name:<30} | {quantity : <15} | {price :<15,} | {subtotal : <15}")
                print('-' * 100)
                print(f"=> Tổng số lượng sản phẩm trong giỏ :{total_quantity}")
                print(f"=> Tổng tiền thanh toán {total_price} đ" )
        case "2" :
            product_id = input("Nhập mã sản phầm: ").strip().upper()
            product_name = input("Nhập tên sản phẩm: ").strip()
            quantity = int(input("Nhập số lượng: "))
            price = int(input("Nhập đơn giá: "))
            if quantity <= 0 or price < 0 :
                print("Lỗi không được nhập số lượng và đơn giá âm !")
                continue
            found = False
            for i in cart_items :
                if i["id"] == product_id: 
                    i["number"] += quantity
                    found = True
                    print("Đã cập nhập số lượng trong giỏ hàng")
                    break
            if not found :
                cart_items.append({
                "id": product_id,
                "name": product_name,
                "number": quantity,
                "price": price
                })
                print("Thêm mới sản phảm thành công !")
        case "3" :
            product_id = input("Nhập mã sản phẩm cần thay đổi: ").strip().upper()
            new_quatity = int(input("Nhập số lượng cần thay đổi: "))
            if new_quatity <= 0 :
                print("Lỗi số lượng phải lớn hơn 0")
                continue
            found = False
            for i in cart_items :
                if i["id"] == product_id :
                    i["number"] = new_quatity
                    found = True
                    print("Cập nhập số lượng thành công ")
                    break
            if found == False :
                print("Không tìm thấy sản phẩm")
        case "4" :
            product_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
            found = False
            for i in cart_items :
                if i["id"] == product_id :
                    cart_items.remove(i)
                    found = True
                    print("Xóa sản phầm thành công !")
                    break
            if found == False :
                print("Mã sản phẩm không tồn tại ")
        case "5" :
            print("Thoát chương trình")
            break
        case _ :
            print("\nNhập lựa chọn không phải số từ 1-5 hoặc nhập chữ.Vui lòng nhập lại !")
            continue