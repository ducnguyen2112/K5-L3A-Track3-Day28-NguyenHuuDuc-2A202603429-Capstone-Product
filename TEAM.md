# Thành viên và phân công · Day 28 Track 3

- Tên nhóm: 1MinhToi
- Mã nhóm (ghi giống hệt trong `TEAM.txt`):1MinhToi

| Họ và tên       | MSHV        | Vai        | Phần việc |
| ------------------ | ----------- | ---------- | ----------- |
| Nguyễn Hữu Đức | 2A202603429 | P1 (kiêm P2–P5) | Hợp đồng, đo, quy lỗi, sửa sản phẩm, cổng và hồ sơ/demo |

**Bài cá nhân:** theo lựa chọn của người học, chỉ khai một thành viên thật. MSHV chính thức giữ nguyên `2A202603429`; không đổi thành mã toàn số hoặc tạo thêm thành viên để vượt bộ kiểm. `run.py check CP0` và `submit-check` gốc yêu cầu ≥3 thành viên có MSHV toàn số nên còn chưa đạt điều kiện hình thức; cần coach chấp thuận ngoại lệ cá nhân. Không sửa bộ kiểm FROZEN.

| Mã | Vai                                     | Dẫn chặng      | Việc chính                                                                      |
| --- | --------------------------------------- | ---------------- | --------------------------------------------------------------------------------- |
| P1  | Trưởng hợp đồng                    | CP1 (15–55′)   | `starter/contracts.py`; mỗi ranh giới có ca đúng, thiếu, độc            |
| P2  | Trưởng đo                            | CP2, CP4 so cặp | `starter/full_chain.py`, `starter/compare.py`; mọi số có k, n, CI          |
| P3  | Trưởng quy lỗi                       | CP3 (90–125′)  | `starter/attribution.py`; bảng nhãn trước/sau, lý do chọn chỗ sửa       |
| P4  | Trưởng sửa sản phẩm                | CP4 (125–170′) | `product/*.py`; mỗi lỗi một commit, chạy lại `all` sau mỗi lỗi         |
| P5  | Trưởng hồ sơ và demo, điều phối | CP0, CP5, CP6    | `starter/readiness.py`, `READINESS.md`, `DEMO_SCRIPT.md`; giữ giờ và tag |

Nhóm 4 người: P2 kiêm P5. Nhóm 3 người: P1 kiêm P3, P2 kiêm P5. Ở CP4, cả nhóm cùng đọc bảng quy lỗi; P4 sửa, một người khác đọc lại diff trước khi commit.

Điền tệp này trước phút 15. Cột MSHV chỉ ghi chữ số: `submit-check` dùng nó để tìm `submission/INDIVIDUAL/<MSHV>.md` của từng người, và chữ số cuối chọn lát cắt phân tích cá nhân.
