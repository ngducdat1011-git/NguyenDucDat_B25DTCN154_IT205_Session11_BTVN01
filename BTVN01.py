# Thông tin sản phẩm ban đầu
product_info = ("SP001", "Áo polo nam", "Size L", 299000)

# Lấy mã sản phẩm
product_code = product_info[0]

# Lấy tên sản phẩm
product_name = product_info[1]

# Đếm số lượng thông tin sản phẩm
product_length = len(product_info)

# Cập nhật giá bán
product_info[3] = 279000

print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info)


""" 
- tuple product_info ban đầu có phần tử
- phần tử SP001 đang nằm ở index[0]
- sai do mã sản phẩm đang ở vị trí index[0] chứ không phải vị trí 1
- Phần tử "Áo Polo Nam" đang nằm ở index[1]
- sai do tên sản phẩm đang ở vị trí index[1] chứ không phải vị trí 2
- python không có phương thức length() mà phải dùng len()
- muốn đếm số phần tử ta dùng len()
- tuple() là kiểu bất biến nên không thể sửa trực tiếp phần tử 
"""