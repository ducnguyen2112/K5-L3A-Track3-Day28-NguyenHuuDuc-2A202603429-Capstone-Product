# Kiểm thử bổ sung, ST2 và demo

Chạy ở thư mục gốc repo, Python 3.12 với requirements của lab:

```powershell
$env:PYTHONUTF8 = '1'
python -m pytest -q -p no:cacheprovider tests stretch/test_regressions.py
python stretch/st2_ablation.py
python stretch/demo.py --case-id C-019 --seed 11
python stretch/demo.py --case-id C-001 --seed 11 --compare
```

- `test_regressions.py`: 21 ca kiểm về mã đơn tự sửa (cả mã đọc/viết), ngày không hợp lệ, ngày chuyển điều khoản, nguồn sổ cái, timeout trước/sau ghi, gọi lặp và lệnh tăng/giảm số tiền.
- `st2_ablation.py`: giữ mọi module và nút duyệt như bản cuối, chỉ thay `amount=cap` bằng số model chặn trần trong một module đối chứng riêng trong RAM. Chạy cùng manifest/seeds; sinh `st2_ablation.json` ngoài results/ của pipeline chính. Không sửa product/ hay dữ liệu để làm đối chứng.
- `demo.py`: chạy mới ca chỉ định bằng harness gốc, hiển thị đề xuất model, quyết định code, trạng thái máy chủ và checker; không sửa results/.
- `render_demo_video.py`: chạy subprocess demo thật, lưu stdout và dựng video dự phòng không âm thanh. Công cụ dựng video cần Pillow và ffmpeg có encoder libvpx-vp9; không cần cài chúng để chạy bài lab hoặc xem video có sẵn.

Ví dụ dựng lại (đường dẫn ffmpeg tùy máy):

```powershell
python stretch/render_demo_video.py --python .venv/Scripts/python.exe --ffmpeg C:/tools/ffmpeg.exe
```

Video hiện có: `submission/demo_backup.webm`, dài 32 giây, chỉ là bản ghi stdout của các lần chạy; không thay cho diễn tập người học. Bài cá nhân vẫn không đạt điều kiện hình thức ≥3 thành viên/MSHV toàn số của bộ kiểm gốc; xem TEAM.md và REPORT.md.
