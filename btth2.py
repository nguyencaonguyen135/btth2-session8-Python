shop_name = ""
product_name = ""
product_description = ""
category_name = ""
keywords = []
discount_codes = []

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM =====")
    print("1. Nhập dữ liệu sản phẩm và xem báo cáo")
    print("2. Chuẩn hóa tên Shop")
    print("3. Kiểm tra mã giảm giá hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ").strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    choice = int(choice)

    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    if choice == 1:
        shop_name = input("Nhập tên shop: ").strip()

        if shop_name == "":
            print("Tên shop không được bỏ trống")
            continue

        product_name = input("Nhập tên sản phẩm: ").strip()

        product_description = input(
            "Nhập mô tả sản phẩm: "
        ).strip()

        if product_description == "":
            print("Mô tả sản phẩm không được rỗng")
            continue

        category_name = input(
            "Nhập danh mục sản phẩm: "
        ).strip()

        keyword_input = input(
            "Nhập danh sách từ khóa: "
        )

        shop_name = shop_name.strip()
        product_name = product_name.title()
        product_description = product_description.strip()
        category_name = category_name.lower().strip()

        keyword_list = keyword_input.split(",")
        clean_keywords = []

        for keyword in keyword_list:
            clean_keywords.append(keyword.strip())

        keywords = clean_keywords

        description_length = len(product_description)

        print("\n===== BÁO CÁO SẢN PHẨM =====")
        print(f"Tên shop               : {shop_name}")
        print(f"Tên sản phẩm           : {product_name}")
        print(f"Mô tả sản phẩm         : {product_description}")
        print(f"Độ dài mô tả           : {description_length}")
        print(f"Danh mục               : {category_name}")
        print(f"Danh sách từ khóa      : {keywords}")
        print(f"Số lượng từ khóa       : {len(keywords)}")
        print(f"Mô tả chữ thường       : {product_description.lower()}")
        print(f"Mô tả chữ hoa          : {product_description.upper()}")

    elif choice == 2:

        raw_shop_name = input(
            "Nhập tên shop cần chuẩn hóa: "
        ).strip()

        if raw_shop_name == "":

            print("Tên shop không được bỏ trống")
            continue

        normalized_shop = raw_shop_name.lower()
        normalized_shop = normalized_shop.replace(" ", "-")

        if not normalized_shop.startswith("shop-"):

            normalized_shop = "shop-" + normalized_shop

        print(f"Tên shop ban đầu       : {raw_shop_name}")
        print(f"Tên shop chuẩn hóa     : {normalized_shop}")


    elif choice == 3:

        discount_code = input(
            "Nhập mã giảm giá: "
        ).strip()

        if discount_code == "":
            print("Mã giảm giá không được rỗng")

        elif " " in discount_code:
            print("Mã giảm giá không được chứa khoảng trắng")

        elif len(discount_code) < 6 or len(discount_code) > 12:
            print("Mã giảm giá phải có độ dài từ 6 đến 12 ký tự")

        elif discount_code != discount_code.upper():
            print("Mã giảm giá phải được viết hoa toàn bộ")

        elif not discount_code.startswith("SALE"):
            print("Mã giảm giá phải bắt đầu bằng SALE")
        
        elif not discount_code.isalnum():
            print("Mã giảm giá chỉ được chứa chữ cái và chữ số")

        else:
            print("Mã giảm giá hợp lệ")
            discount_codes.append(discount_code)
            print("Danh sách mã giảm giá hiện tại:")
            print(discount_codes)

    elif choice == 4:

        if product_description == "":
            print("Chưa có mô tả sản phẩm")
            continue

        find_keyword = input(
            "Nhập từ khóa cần tìm: "
        ).strip()

        replace_keyword = input(
            "Nhập từ khóa thay thế: "
        ).strip()

        if find_keyword in product_description:

            count_keyword = product_description.count(
                find_keyword
            )

            new_description = product_description.replace(
                find_keyword,
                replace_keyword
            )

            print("\n===== KẾT QUẢ THAY THẾ =====")
            print(
                f"Số lần xuất hiện của từ khóa: {count_keyword}"
            )
            print("Mô tả sau khi thay thế:")
            print(new_description)

        else:
            print("Không tìm thấy từ khóa trong mô tả sản phẩm")


    elif choice == 5:
        print("Thoát chương trình")
        break