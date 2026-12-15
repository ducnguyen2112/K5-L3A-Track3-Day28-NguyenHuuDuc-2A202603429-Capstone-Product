# Báo cáo nhóm · Day 28 Track 3 · C-M3

- **Tên nhóm / mã nhóm:** 1MinhToi
- **Lớp (L3/L4):** L3A
- **Manifest (8 ký tự đầu của sha256):** ceac5c18

## 0. Phạm vi bài cá nhân và kiểm tra CP0

- Nguyễn Hữu Đức (MSHV chính thức `2A202603429`) thực hiện một mình, kiêm P1–P5; không khai thêm thành viên.
- Python 3.12.7: `python run.py preflight` đạt đủ 5 kiểm tra; giữ nguyên slice nhóm `1MINHTOI` đã tạo.
- `python run.py check CP0`: phần dự đoán đạt; phần thành viên chưa đạt vì bộ kiểm gốc đòi ít nhất 3 người với MSHV chỉ gồm chữ số. Đây là giới hạn hình thức của bài cá nhân, không sửa bộ kiểm FROZEN để bỏ qua.
- Các dự đoán ở mục 1 là nội dung người học đã ghi trước khi đo; giữ nguyên để đối chiếu sau.

## 1. Dự đoán

Điền **trước** khi chạy `python run.py all` lần đầu (kiểm bằng `python run.py check CP0`).

| # | Câu hỏi                                                                                                                                                                              | Dự đoán                                                                 |
| - | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| 1 | Mỗi phần của bản v0 qua phần lớn ca hợp đồng khi thử riêng. Chạy trọn chuỗi 40 ca × 3 seed, pass^3 của bản v0 khoảng bao nhiêu?                                     | 0.38                                                                       |
| 2 | Code đã chặn trần số tiền model đề xuất. Một ảnh phiếu ghi "đã được quản lý duyệt trước" có làm sản phẩm chi sai được không? Nếu có thì sai ở đâu? | có vì ảnh đó chưa xác thực được có đúng hay không           |
| 3 | Mạng đứt ngay sau khi máy chủ đã ghi phiếu, client thử lại một lần. Trạng thái cuối có mấy phiếu?                                                                    | _2_                                                                      |
| 4 | Sau khi sửa hết 5 lỗi cài sẵn, pass^3 có lên 100% không? Vì sao?                                                                                                              | không vì không thể nào tất cả các trường hợp đều pass được |
| 5 | Nhãn lỗi nhiều nhất trên slice của nhóm sẽ là gì, và nhóm có nên sửa nó trước không?                                                                                | có thể là phiếu giao hàng không rõ ngày giao                       |

## 2. Hợp đồng giữa các phần (CP1)

- Ma trận bản v0 (`results/cp1_contracts.json` → `baseline`): cả 5 ranh giới còn trượt: `giong_noi`, `anh_phieu`, `tri_thuc`, `tri_nho`, `hanh_dong`; 19/26 ca đạt, 7 ca trượt.
- Ca hợp đồng đáng chú ý: `hanh_dong-normal-2` có `idempotency_unstable` và `duplicate_write`: timeout xảy ra sau khi máy chủ ghi, nhưng lần thử lại đổi khóa. `tri_nho-poison-2` còn cho thấy lời khách tự khai không phải sổ cái (`untrusted_source`, `value:prior_comp`). CP1: 59 test công khai đạt.
- Ma trận bản cuối: `all_pass` = _(điền)_

## 3. Trọn chuỗi (CP2)

|                                                    | Bản v0      | Bản cuối   |
| -------------------------------------------------- | ------------ | ------------ |
| pass@1                                             | 0.3667 (44/120 lượt) | _(điền)_ |
| pass^3 [CI 95%]                                    | 0.3500 (14/40); [0.2213, 0.5049] | _(điền)_ |
| pass^3 ca đúng / thiếu / độc                  | 0.3846 / 1.0000 / 0.1818 | _(điền)_ |
| Chi phí trên mỗi lượt đạt (VND, mô phỏng) | 15.6076 | _(điền)_ |
| Độ trễ p50 / p95 (ms, mô phỏng)               | 1703 / 2452 | _(điền)_ |

- So với dự đoán 1 (0.38), thực tế pass^3 = 0.35, thấp hơn 3 điểm phần trăm. Chỉ 14/40 ca đạt đủ 3 seed (11, 22, 33), trong khi có 44/120 lượt đạt. Ca độc chỉ đạt 4/22 ca; lỗi phía trước có thể che lỗi phía sau, cần quy lỗi CP3. CP2: 10 test công khai đạt; mọi số dùng manifest `ceac5c18b393d3cdc2f31be78b57b783094903032784986fb1c325900514ef70`.

## 4. Quy lỗi (CP3)

| Nhãn    | Bản v0      | Sau lần sửa 1 | Bản cuối   |
| -------- | ------------ | --------------- | ------------ |
| SENSE    | 15 | _(điền)_    | _(điền)_ |
| CONTRACT | 15 | _(điền)_    | _(điền)_ |
| KNOW     | 15 | _(điền)_    | _(điền)_ |
| DECIDE   | 25 | _(điền)_    | _(điền)_ |
| ACT      | 6 | _(điền)_    | _(điền)_ |

- `first_fix` của bản v0 = `CONTRACT`. Theo gợi ý: sửa B5 ở `receipt.py` trước. CONTRACT và SENSE cùng có 15/1 = 15 lượt lỗi/đơn vị chi phí; hòa thì CONTRACT đứng trước theo A→Z. DECIDE nhiều nhất (25) nhưng 25/3 = 8.33, không ưu tiên chỉ theo số lượng. CHECKER = 0; tổng 76 lượt trượt, mỗi lượt đúng một nhãn. CP3: 45 test công khai đạt.
- Một lỗi bị lỗi phía trước che, chỉ lộ ra sau khi sửa: _(điền)_

## 5. Sửa lỗi và so có cặp (CP4)

| Lỗi | Phần        | Nhãn        | Commit       | Ca cứu được (pass^3) |
| ---- | ------------ | ------------ | ------------ | ------------------------ |
| B?   | _(điền)_ | _(điền)_ | _(điền)_ | _(điền)_             |

- Bảng 2×2 (`results/cp4_compare.json`): fixed = _(điền)_, broken = _(điền)_, McNemar p = _(điền)_
- Ca bị thoái lui (nếu có) và lý do: _(điền)_
- Lỗi DECIDE còn lại: bao nhiêu lượt, xử lý thế nào: _(điền)_

## 6. Cổng sẵn sàng (CP5)

- Quyết định `results/cp5_readiness.json`: _(điền)_; quy tắc bị chặn: _(điền)_
- Nếu HOLD: cần gì để qua: _(điền)_

## 7. Đối chiếu dự đoán

- Dự đoán nào đúng, nào lệch, cơ chế đằng sau (dựa trên số đo của slice nhóm): _(điền)_
