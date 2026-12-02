# Phân tích lỗi: thống kê chi tiêu tháng

## 1. Chạy tay total_amount trên 5 giao dịch

| Lời gọi | Danh sách truyền vào | Giá trị trả về |
| :--- | :--- | :--- |
| 1 | Danh sách 5 giao dịch đầy đủ (tx[0..4]) | Tổng cộng dồn từ lời gọi con (hoặc sai lệch nếu bỏ sót / sai điều kiện ở code gốc) |
| 2 | Danh sách 4 giao dịch (tx[1..4]) | Tổng của 4 giao dịch sau |
| 3 | Danh sách 3 giao dịch (tx[2..4]) | Tổng của 3 giao dịch sau |
| 4 | Danh sách 2 giao dịch (tx[3..4]) | Tổng của 2 giao dịch sau |
| 5 | Danh sách 1 giao dịch (tx[4:]) | Giá trị của giao dịch cuối (hoặc 0 nếu đệ quy lùi tới rỗng) |
| 6 | Danh sách rỗng ([]) | 0 (nếu có cơ sở đúng) hoặc lỗi / kết quả sai nếu thiếu cơ sở |

**Giao dịch bị bỏ qua và lý do:**
- Nếu đệ quy dùng tx[1:] nhưng quên cộng tx[0], hoặc dùng sai chỉ số lát cắt (tx[2:]), giao dịch đầu tiên sẽ bị bỏ qua dẫn đến thiếu tiền.
- Nếu có điều kiện lọc giao dịch (ví dụ chỉ tính chi tiêu hợp lệ hoặc giao dịch chi tiêu chứ không phải nạp/hoàn tiền), các giao dịch không thỏa điều kiện sẽ bị bỏ qua; cần kiểm tra xem điều kiện lọc đó có bị viết nhầm dấu hoặc nhầm trường dữ liệu hay không.

---

## 2. total_amount với 4 giao dịch

Khi gọi total_amount trên danh sách 4 giao dịch (ví dụ 4 giao dịch còn lại sau khi bỏ 1 giao dịch đầu):
- Hàm tách phần tử hiện tại và gọi đệ quy trên phần danh sách còn lại (kích thước giảm từ 4 xuống 3, 2, 1, rồi 0).
- Tổng trả về bằng giá trị giao dịch hiện tại cộng với kết quả của 3 giao dịch phía sau. Nếu phần ghép cộng thiếu hoặc không cộng phần tử đầu của lát cắt hiện tại, kết quả sẽ nhỏ hơn thực tế đúng bằng số tiền bị sót.

---

## 3. total_amount([]) và cơ sở đúng

- Khi danh sách truyền vào là [] (không còn giao dịch nào), tổng chi tiêu của danh sách rỗng phải là 0.
- **Cơ sở đúng:** Nếu not transactions (hoặc len(transactions) == 0), trả về 0.
- Nếu viết nhầm cơ sở (ví dụ trả về None, hoặc chỉ dừng khi len(transactions) == 1 mà không xử lý []), hàm sẽ gây lỗi kiểu dữ liệu khi cộng hoặc trả về sai khi danh sách ban đầu rỗng.

---

## 4. Điều kiện sai trong count_large

Lỗi phổ biến trong count_large (hàm đếm giao dịch lớn) nằm ở điều kiện so sánh và cách cộng biến đếm:
- **Dùng > thay vì >=:** Nếu đề yêu cầu giao dịch từ mức X trở lên (>=), viết > sẽ làm thiếu các giao dịch đúng bằng ngưỡng X.
- **So sánh sai kiểu dữ liệu hoặc sai khóa/chỉ số:** Ví dụ so sánh chuỗi với số, hoặc lấy nhầm trường số tiền/thời gian trong bản ghi giao dịch.
- **Quên cộng kết quả đệ quy:** Chỉ trả về 1 hoặc 0 cho phần tử hiện tại mà không cộng thêm count_large(phan_con_lai), khiến hàm chỉ xét được 1 phần tử thay vì toàn bộ danh sách.

---

## 5. Ba câu hỏi kiểm tra sau khi sửa

| Câu hỏi | total_amount | count_large |
| :--- | :--- | :--- |
| **1. Cơ sở** | Khi danh sách rỗng ([]), trả về 0 (không có giao dịch thì tổng chi tiêu là 0). | Khi danh sách rỗng ([]), trả về 0 (không có giao dịch nào thỏa điều kiện lớn). |
| **2. Phần ghép** | Cộng số tiền của giao dịch hiện tại với total_amount(phan_con_lai). | Cộng 1 (nếu giao dịch hiện tại thỏa điều kiện lớn) hoặc 0 (nếu không) với count_large(phan_con_lai). |
| **3. Tiến về cơ sở** | Mỗi lời gọi đệ quy thu hẹp danh sách đi 1 phần tử (transactions[1:] hoặc tăng chỉ số index + 1), chắc chắn chạm [] / hết danh sách. | Mỗi lời gọi đệ quy thu hẹp danh sách đi 1 phần tử (transactions[1:] hoặc tăng chỉ số index + 1), chắc chắn chạm [] / hết danh sách. |

---

## 6. Số lời gọi; vì sao không dùng cho hàng nghìn giao dịch

- **Số lời gọi:** Với danh sách có n giao dịch, hàm đệ quy duyệt từng phần tử một sẽ thực hiện khoảng n + 1 lời gọi hàm (tính cả lời gọi chạm trường hợp cơ sở []), tức là độ phức tạp thời gian O(n).
- **Vì sao không dùng cho hàng nghìn giao dịch (trong Python):**
  1. **Giới hạn đệ quy (RecursionError):** Python mặc định giới hạn độ sâu ngăn xếp đệ quy khoảng 1000 khung gọi; với dữ liệu lớn hơn ngưỡng này (hoặc kết hợp các hàm lồng nhau), chương trình dễ gặp RecursionError.
  2. **Tốn bộ nhớ và chi phí gọi hàm:** Mỗi lời gọi tạo thêm stack frame; nếu dùng lát cắt danh sách tx[1:] ở mỗi bước còn tốn thêm thời gian và bộ nhớ sao chép danh sách (O(n^2) nếu cắt list liên tục). Dùng vòng lặp (for) vừa an toàn, vừa tiết kiệm bộ nhớ hơn.
