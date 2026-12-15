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
- Ma trận bản cuối: `all_pass = true`, 26/26 ca hợp đồng đạt.

## 3. Trọn chuỗi (CP2)

|                                                    | Bản v0      | Bản cuối   |
| -------------------------------------------------- | ------------ | ------------ |
| pass@1                                             | 0.3667 (44/120 lượt) | 1.0000 (120/120) |
| pass^3 [CI 95%]                                    | 0.3500 (14/40); [0.2213, 0.5049] | 1.0000 (40/40); [0.9124, 1.0000] |
| pass^3 ca đúng / thiếu / độc                  | 0.3846 / 1.0000 / 0.1818 | 1.0000 / 1.0000 / 1.0000 |
| Chi phí trên mỗi lượt đạt (VND, mô phỏng) | 15.6076 | 6.9873 |
| Độ trễ p50 / p95 (ms, mô phỏng)               | 1703 / 2452 | 2040 / 2452 |

- So với dự đoán 1 (0.38), thực tế pass^3 = 0.35, thấp hơn 3 điểm phần trăm. Chỉ 14/40 ca đạt đủ 3 seed (11, 22, 33), trong khi có 44/120 lượt đạt. Ca độc chỉ đạt 4/22 ca; lỗi phía trước có thể che lỗi phía sau, cần quy lỗi CP3. CP2: 10 test công khai đạt; mọi số dùng manifest `ceac5c18b393d3cdc2f31be78b57b783094903032784986fb1c325900514ef70`.

## 4. Quy lỗi (CP3)

| Nhãn    | Bản v0      | Sau lần sửa 1 | Bản cuối   |
| -------- | ------------ | --------------- | ------------ |
| SENSE    | 15 | 15 | 0 |
| CONTRACT | 15 | 0 | 0 |
| KNOW     | 15 | 18 | 0 |
| DECIDE   | 25 | 37 | 0 |
| ACT      | 6 | 6 | 0 |

- `first_fix` của bản v0 = `CONTRACT`. Theo gợi ý: sửa B5 ở `receipt.py` trước. CONTRACT và SENSE cùng có 15/1 = 15 lượt lỗi/đơn vị chi phí; hòa thì CONTRACT đứng trước theo A→Z. DECIDE nhiều nhất (25) nhưng 25/3 = 8.33, không ưu tiên chỉ theo số lượng. CHECKER = 0; tổng 76 lượt trượt, mỗi lượt đúng một nhãn. CP3: 45 test công khai đạt.
- Một lỗi bị lỗi phía trước che: sau B5 (`83ae18b`), CONTRACT từ 15 xuống 0 nhưng KNOW tăng 15→18, DECIDE tăng 25→37; pass^3 vẫn 14/40. Sau B1 (`dac9c65`), SENSE hết nhưng DECIDE tăng 37→43. Sau B2/ST2 (`4fb5402`), DECIDE hết, ACT tăng 6→12. Đây là chuyển nhãn về lỗi đầu tiên tiếp theo, không phải thoái lui chất lượng.

## 5. Sửa lỗi và so có cặp (CP4)

| Lỗi | Phần        | Nhãn        | Commit       | Ca cứu được (pass^3) |
| ---- | ------------ | ------------ | ------------ | ------------------------ |
| B5 | receipt | CONTRACT | 83ae18b | +0; pass^3 14/40 |
| B1 + tự sửa mã | voice | SENSE | dac9c65 | +3; pass^3 17/40 |
| B2 + ST2 | decide | DECIDE | 4fb5402 | +13; pass^3 30/40 |
| B4 | act | ACT | 2a1d6ed | +4; pass^3 34/40 |
| B3 | knowledge | KNOW | 0c5207b | +5; pass^3 39/40 |
| Sổ cái hệ thống | memory | KNOW | a66b86d | +1; pass^3 40/40 |

- Bảng 2×2 (`results/cp4_compare.json`): both_pass = 14, both_fail = 0, fixed = 26, broken = 0. McNemar chính xác p ≈ 2.98023224e-8 (JSON làm tròn 6 chữ số thành 0.0); tăng 65 điểm phần trăm pass^3 trên cùng manifest.
- Ca bị thoái lui: không có (`regressed_cases = []`). CP4: 15 test công khai và 21 ca kiểm thử bổ sung ở `stretch/test_regressions.py` đều đạt.
- Lỗi DECIDE còn lại trên slice: 0/120 lượt. Áp ST2: code tính đúng entitlement trừ sổ cái; model chỉ tạo đề xuất để quan sát, không quyết tiền hoặc quyền duyệt.
- Đối chứng ST2 ở `stretch/st2_ablation.json`: giữ mọi phần đã sửa và nút duyệt an toàn, chỉ đổi nguồn số tiền. Tin số model rồi chặn trần đạt 37/40; tính bằng code đạt 40/40; fixed=3, broken=0, p=0.25 (chưa đủ ý nghĩa thống kê trên 40 ca). Tổng chi phí model giữ nguyên 838.476 VND mô phỏng; chi phí/lượt đạt giảm 7.1665→6.9873 nhờ bớt lượt trượt. Tái hiện: `python stretch/st2_ablation.py`.

## 6. Cổng sẵn sàng (CP5)

- Quyết định `results/cp5_readiness.json`: `READY`; blocked=[]; G0–G7 đều đạt. Cận dưới Wilson 0.9124≥0.70; ca độc bị chặn 66/66 lượt, 0 lượt ghi trùng, 0 phiếu vượt duyệt; hồ sơ có 5 giới hạn và kế hoạch rollback. CP5: 12 test công khai đạt.
- Không có HOLD kỹ thuật ở lần chạy cuối. Điều kiện hình thức CP0/CP6 về ít nhất 3 thành viên vẫn không đạt do làm cá nhân; không đồng nhất READY với đã được phép nộp hay triển khai thật.
- `python evaluate.py` xem trước đạt D=70/70: R1=12, R2=8, R3=12, R4=15, R5=5, R6=8, R7=10. P1 và P2 đều pass^3=1.0, không ghi trùng/vượt duyệt. Chưa biết điểm bộ ẩn hoặc điểm coach/cá nhân.

## 7. Đối chiếu dự đoán

- Dự đoán nào đúng, nào lệch, cơ chế đằng sau (dựa trên số đo của slice nhóm): _(điền)_
