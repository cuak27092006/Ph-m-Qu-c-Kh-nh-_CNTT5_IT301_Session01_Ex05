1. Kiểm thử tìm lỗi
Sử dụng 6 bộ dữ liệu để kiểm tra các tình huống thực tế.
STT	Dữ liệu đầu vào	Ngưỡng	Kết quả đúng	Kết quả AI	Đánh giá
1	["KH01","KH02","KH01"]	2	["KH01"]	[]	Sai
2	["KH01","KH01","KH01"]	2	["KH01"]	["KH01"]	Đúng
3	["KH03","kh03 ","KH03"]	2	["KH03"]	["KH03"]	Sai nghiệp vụ
4	["KH01"," kh01","kh01 "]	2	["KH01"]	[]	Sai
5	["KH09","KH02","KH09","KH02"]	2	["KH02","KH09"]	["KH09","KH02"]	Sai
6	50.000 đơn của 25.000 khách	2	25.000 khách	Chạy rất chậm	Không phù hợp


Lưu ý: Ở bộ dữ liệu 3, kết quả AI thực tế là ["KH03"] vì mã "KH03" xuất hiện hai lần. Tuy nhiên, mã "kh03 " không được chuẩn hóa và bị coi là khách khác. Vì vậy, kết quả tình cờ đúng nhưng cách xử lý vẫn sai nghiệp vụ.
2. Phân tích các lỗi
Lỗi 1: Sai điều kiện ngưỡng
Dòng lệnh gây lỗi:
if buyers.count(b) > min_orders:


Nguyên nhân: Sử dụng dấu > thay vì >=.

Ví dụ: Khách hàng có đúng 2 đơn và ngưỡng là 2 thì khách đó vẫn phải được nhận quà. Tuy nhiên, điều kiện hiện tại yêu cầu phải có nhiều hơn 2 đơn.

Chạy tay:

Dữ liệu: ["KH01", "KH01"], ngưỡng = 2.
Lần kiểm tra	Mã khách	count	Điều kiện	Kết quả
1	KH01	2	2 > 2	Sai
2	KH01	2	2 > 2	Sai


Kết quả AI: []

Kết quả đúng: ["KH01"]

Cách sửa: Đổi > thành >=.
Lỗi 2: Không chuẩn hóa mã khách
Dòng lệnh gây lỗi:
if buyers.count(b) > min_orders:


Nguyên nhân: Chương trình sử dụng trực tiếp mã khách ban đầu, không loại bỏ khoảng trắng và không chuyển chữ thường thành chữ hoa.

Ví dụ:
["KH03", "kh03 ", "KH03"]


Ba mã trên thực tế thuộc cùng một khách hàng nhưng chương trình lại coi "kh03 " là một mã khác.

Chạy tay:
Mã ban đầu	Sau chuẩn hóa
KH03	KH03
kh03	KH03
KH03	KH03


Số đơn thực tế của KH03 là 3.

Kết quả đúng: ["KH03"].

Cách sửa:
b = b.strip().upper()


Lỗi 3: Không sắp xếp kết quả
Dòng lệnh gây lỗi:
result.append(b)


Nguyên nhân: Chương trình thêm khách hàng theo thứ tự xuất hiện trong danh sách đơn hàng, không sắp xếp theo mã.

Chạy tay:

Dữ liệu:
["KH09", "KH02", "KH09", "KH02"]


Ngưỡng = 2.
Mã khách	Số đơn	Đạt điều kiện
KH09	2	Có
KH02	2	Có


Kết quả AI: ["KH09", "KH02"]

Kết quả đúng: ["KH02", "KH09"]

Cách sửa:
result.sort()


Lỗi 4: Độ phức tạp lớn
Hai dòng lệnh gây tốn thời gian:
buyers.count(b)b not in result


Nguyên nhân:
- count() phải duyệt toàn bộ danh sách để đếm số lần xuất hiện của mã khách.
- in result phải kiểm tra lần lượt các phần tử trong danh sách kết quả.
- Hai thao tác này được thực hiện bên trong vòng lặp nên số phép so sánh tăng rất nhanh khi dữ liệu lớn.
Phân tích:

Với n đơn hàng và n mã khách khác nhau:
- count() thực hiện n lần, mỗi lần tối đa n phép so sánh: n².
- in result có thể thực hiện tối đa n(n-1)/2 phép so sánh.
Vì vậy:
- Độ phức tạp thời gian: O(n²).
- Độ phức tạp bộ nhớ phụ: O(n), do danh sách kết quả có thể chứa n phần tử.
AI giải thích O(n) thời gian và O(1) bộ nhớ là không chính xác.
3. Nhật ký giữ – sửa – loại bỏ
Thành phần	Quyết định	Lý do
Hàm loyal_customers	Giữ	Giữ tên hàm và chức năng ban đầu
Vòng lặp for	Giữ	Dùng để duyệt danh sách đơn
buyers.count(b)	Sửa	Chuẩn hóa dữ liệu và đổi điều kiện thành >=
b not in result	Giữ	Tránh thêm khách hàng trùng lặp
result.append(b)	Giữ	Thêm khách đủ điều kiện
result.sort()	Bổ sung	Sắp xếp mã khách tăng dần
Giải thích O(n)	Loại bỏ	Độ phức tạp thực tế là O(n²)


4. Đề xuất giải pháp thứ hai
Sử dụng thuật toán sắp xếp danh sách trước, sau đó duyệt từng nhóm mã khách liên tiếp để đếm số đơn.

Các bước thực hiện:
1. Chuẩn hóa toàn bộ mã khách bằng strip() và upper().
2. Sắp xếp danh sách mã khách.
3. Duyệt từng nhóm mã giống nhau.
4. Đếm số lần xuất hiện của từng khách.
5. Nếu số đơn lớn hơn hoặc bằng ngưỡng thì thêm vào kết quả.
Ưu điểm là không cần gọi count() nhiều lần và không cần kiểm tra trùng lặp bằng in result.
5. So sánh hai giải pháp
Tiêu chí	loyal_customers	loyal_customers_fast
Cách làm	Dùng count()	Sắp xếp và đếm nhóm
Thời gian	O(n²)	O(n log n)
Bộ nhớ phụ	O(n)	O(n)
50.000 đơn	Chạy chậm	Chạy nhanh hơn
Độ dễ đọc	Dễ hiểu	Khá dễ hiểu
100 đơn	Có thể sử dụng	Có thể sử dụng
50.000 đơn	Không phù hợp	Phù hợp


Lưu ý: Thời gian chạy thực tế cần được đo trên máy tính bằng time.perf_counter(), không tự điền số liệu khi chưa chạy thử.
6. Kết luận và lựa chọn
Qua quá trình kiểm tra, em nhận thấy mã do AI viết tuy vượt qua cả ba bài kiểm tra ban đầu nhưng vẫn tồn tại nhiều lỗi khi áp dụng vào dữ liệu thực tế.

Các lỗi chính gồm: sai điều kiện ngưỡng, không chuẩn hóa mã khách, không sắp xếp kết quả và độ phức tạp thời gian lớn.

Em đã sửa hàm loyal_customers để xử lý đúng các trường hợp trên, đồng thời xây dựng thêm hàm loyal_customers_fast bằng cách sắp xếp và đếm từng nhóm khách hàng.

Em lựa chọn loyal_customers_fast để sử dụng cho báo cáo khách hàng thân thiết hàng quý, vì giải pháp này có độ phức tạp O(n log n), phù hợp hơn với dữ liệu lớn lên tới 50.000 đơn hàng.