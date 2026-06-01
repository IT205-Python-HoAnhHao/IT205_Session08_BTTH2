while True:
    print("===== HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPPEE =====")
    print("1. Chuẩn hóa dữ liệu sản phẩm và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên shop")
    print("3. Kiểm tra mã giảm giá hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm")
    print("5. Thoát chương trình")

    choice = input("Mời bạn chọn chức năng (1-5): ")
    match choice:
        case "1":
            shop_name = input("Nhập tên shop: ")
            product_name = input("Nhập tên sản phẩm: ")
            product_description = input("Nhập mô tả sản phẩm: ")
            product_category = input("Nhập danh mục sản phẩm: ")
            keyword_list = input("Nhập danh sách từ khóa tìm kiếm: ")

            print(f"Tên shop sau khi loại bỏ khoảng trắng đầu và cuối: {shop_name.strip()}")
            print(f"Tên sản phẩm sau khi loại bỏ khoảng trắng đầu và cuối, viết hoa chữ cái đầu mỗi từ: {product_name.title().strip()}")
            print(f"Mô tả sản phẩm sau khi loại bỏ khoảng trắng đầu và cuối: {product_description.strip()}")
            print(f"Độ dài mô tả sản phẩm: {len(product_description.strip())}")
            print(f"Danh mục sản phẩm sau khi chuẩn hóa khoảng trắng, chuyển hóa thành chữ thường: {product_category.lower().strip()}")
            print(f"Danh sách từ khóa sau khi chuẩn hóa khoảng trắng: {keyword_list.strip()}")

            count_comma = keyword_list.count(",")
            print(f"Số lượng từ khóa tìm kiếm: {count_comma + 1}")

            print(f"Mô tả sản phẩm được chuyển toàn bộ sang chữ thường: {product_description.lower()}")
            print(f"Mô tả sản phẩm được chuyển toàn bộ sang chữ hoa: {product_description.upper()}")
        case "2":
            print(f"Tên shop ban đầu: {shop_name}")
            shop_lower = shop_name.strip().lower()
            shop_replace = shop_lower.replace(" ","-")
            print(f"Tên shop sau khi được chuẩn hóa: shop-{shop_replace}")
        case "3":
            discount_id = input("Nhập mã giảm giá: ")
            if (len(discount_id) == 0):
                print("Mã giảm giá không được rỗng")
            elif (" " in discount_id):
                print("Mã giảm giá không được chứa khoảng trắng")
            elif (len(discount_id) < 6 or len(discount_id) > 12):
                print("Mã giảm giá phải có độ dài từ 6 đến 12 ký tự")
            elif (not discount_id.isupper()):
                print("Mã giảm giá phải được viết hoa toàn bộ")
            elif (not discount_id.isalnum()):
                print("Mã giảm giá chỉ được chứa chữ cái và chữ số")
            elif (not discount_id.startswith("SALE")): 
                print("Mã giảm giá phải bắt đầu bằng chuỗi SALE")
            else:
                print("Mã giảm giá hợp lệ")
            
        case "4":
            find_word = input("Từ khóa cần tìm: ")
            replace_word = input("Từ khóa thay thế: ")

            count_word = product_description.count(find_word)
            if (count_word > 0):
                product_description = product_description.replace(find_word, replace_word)
                print(f"Mô tả sau khi thay thế: {product_description}")
            print(f"Số lần xuất hiện của từ khóa: {count_word}")
        case "5":
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ!")
