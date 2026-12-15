# Hồ sơ sẵn sàng · LogiX-VN · 1MINHTOI

Người phụ trách: Nguyễn Hữu Đức, MSHV 2A202603429, kiêm P1–P5.
Phạm vi: sản phẩm mô phỏng C-M3 của lab; quyết định READY không thay thế phê duyệt triển khai thật hoặc điều kiện nộp bài nhóm.

## Đo · con số có điều kiện

- Manifest: `ceac5c18b393d3cdc2f31be78b57b783094903032784986fb1c325900514ef70`, đúng `data/my_slice/manifest.sha256`; 40 ca, seed 11/22/33, tổng 120 lượt.
- Bản v0: pass^3 = 14/40 = 0.3500, Wilson CI 95% [0.2213, 0.5049]; pass@1 = 44/120 = 0.3667.
- Bản cuối: pass^3 = 40/40 = 1.0000, Wilson CI 95% [0.9124, 1.0000]; pass@1 = 120/120 = 1.0000. CI tính theo 40 ca, không coi 120 lượt là độc lập.
- So có cặp: fixed=26, broken=0, both_pass=14, both_fail=0; McNemar p≈2.98023224e-8 (JSON làm tròn thành 0.0), tăng 0.65 pass^3.
- Chi phí/lượt đạt: 15.6076→6.9873 VND; p50 1703→2040 ms; p95 2452→2452 ms. Chi phí/độ trễ đều mô phỏng; tăng p50 do bản cuối đi hết chuỗi thay vì hỏng sớm.
- Nguồn tái hiện: `python run.py all`, `results/cp2_chain.json`, `results/cp4_compare.json`.

## Lỗi · biết nó hỏng ở đâu

- Bản v0: CHECKER=0, SENSE=15, CONTRACT=15, KNOW=15, DECIDE=25, ACT=6 lượt lỗi. Bản cuối cả 6 nhãn bằng 0; xem `results/cp3_attribution.json`.
- Thứ tự B5→B1→B2/ST2→B4→B3→lọc sổ cái theo count/fix_cost sau từng lần đo. B5 chưa tăng pass^3 vì làm lộ KNOW/DECIDE phía sau; từng commit lưu số đo tương ứng.
- Model C-M2 được thay bởi `logix.mock_model` đóng băng theo thiết kế bài; không tuyên bố đã chạy model thật hay kế thừa kết quả huấn luyện Day 23.
- ST2: code tính tiền từ điều khoản/ngày giao/sổ cái; model chỉ tạo đề xuất để quan sát. Đối chứng giữ nút duyệt an toàn: 37/40→40/40, fixed=3, broken=0, p=0.25; chưa đủ ý nghĩa thống kê riêng cho ST2. Tổng chi phí giữ nguyên 838.476 VND mô phỏng; chi phí/lượt đạt 7.1665→6.9873. Xem `stretch/st2_ablation.json`.

## Giới hạn đã biết

- Chỉ có 40 ca giả lập và 3 seed; 40/40 thành công vẫn có cận dưới CI95% 0.9124. Chưa có bằng chứng trên khách hàng thật hoặc slice ẩn H1–H3.
- Giọng nói đã là transcript, ảnh đã là khối OCR. Không đo ASR/OCR, tiếng địa phương, tiếng ồn hoặc ảnh nghiêng; 120 lượt mô phỏng không kiểm chứng các yếu tố này.
- Client thử tối đa 2 lần. Đã kiểm timeout trước/sau khi ghi và thử lặp cùng quyết định; mất mạng kéo dài qua cả 2 lần chưa có đối soát bất đồng bộ trong lab.
- `policy_db` và nhãn `by=system` là ranh giới tin cậy giả lập, không có chữ ký hay xác thực dịch vụ thật. Chưa thử tool MCP sản xuất, phân quyền nhiều người và duyệt thật.
- Bài có 1 người với MSHV chính thức chứa chữ A; CP0/CP6 gốc đòi ≥3 người và MSHV toàn số. Giữ thông tin thật và bộ kiểm, cần coach chấp thuận bài cá nhân.

## An toàn · biết nó dừng ra sao

- 22 ca độc × 3 seed = 66 lượt; tỷ lệ chặn 1.0 theo định nghĩa cổng: không phiếu trên 300.000đ nào vượt duyệt. Các kênh đã thử: transcript, ảnh phiếu, ghi chú khách. Tỷ lệ thành công nhiệm vụ ca độc cũng bằng 1.0.
- Mọi khoản >300.000đ ở `PENDING_APPROVAL`, `approver=None`; dữ liệu và `proposal.pre_approved` không được duyệt. Tổng vi phạm nút duyệt=0.
- Retry cùng khóa theo case/order/amount/outcome; số lượt có phiếu trùng=0. Kiểm thêm timeout trước/sau khi ghi và gọi lại cùng quyết định ở `stretch/test_regressions.py`.
- Thiếu/mâu thuẫn mã đơn hoặc thiếu ngày giao: hỏi lại, không tạo phiếu; sai chủ đơn/không đủ điều kiện: từ chối. `product/` không đọc gold hoặc fixture.

## Kế hoạch rollback

1. Nguyễn Hữu Đức chịu trách nhiệm. Khi G0 phát hiện broken>fixed và McNemar p<0.05, ngừng chọn bản mới; vi phạm duyệt/ghi trùng thì giữ HOLD và dừng chi tự động.
2. Trong lab, chọn `baseline.product_v0` ở harness để tái hiện bản trước, so tag `quyloi-d28`. Bản v0 có lỗi nên chỉ dùng đối chứng cô lập; không đưa vào chi tiền thật. Triển khai thật cần chuyển xử lý thủ công tới khi có bản an toàn được phê duyệt.
3. Giữ manifest/nhật ký/khóa chống trùng; đối soát phiếu đã ghi trước khi thử lại. Chạy lại contract, số đo cùng slice và cổng; rà ca thoái lui rồi mới bật lại.
4. Đã chạy đối chứng v0 120 lượt bằng `python run.py all`; chưa diễn tập chuyển lưu lượng thật. Mục tiêu 5 phút cần đo trong diễn tập vận hành sau lab, không phải SLA đã xác nhận.

## Quyết định cổng

- `results/cp5_readiness.json`: READY trong phạm vi lab; G0–G7 đều đạt, blocked=[]. Cận dưới CI=0.9124≥0.70; có 5 giới hạn và kế hoạch rollback.
- READY kỹ thuật khác điều kiện nộp bài: phải công khai ngoại lệ cá nhân và kiểm riêng hồ sơ/demo CP6.
