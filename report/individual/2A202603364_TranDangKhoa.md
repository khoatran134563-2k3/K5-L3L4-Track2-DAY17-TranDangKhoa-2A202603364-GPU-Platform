# Báo cáo cá nhân · Lab 17

## 1. Thông tin học viên

- Họ và tên: Trần Đăng Khoa
- MSSV: 2A202603364
- Lớp: L3A · Cohort 5 · Track 2
- Ngày học Day17: 01/12/2026
- [Repository bài nộp](https://github.com/khoatran134563-2k3/K5-L3L4-Track2-DAY17-TranDangKhoa-2A202603364-GPU-Platform)
- Laptop S2: Windows 11, Intel Core i7-1165G7, 4 core vật lý / 8 logical CPU, RAM 15,7 GB, Python 3.13.14. [Kiểm tra local](../../results/local.json)

## 2. Tóm tắt cách làm



## 3. Kết quả và bằng chứng

### S1 — GPU

CP1: laptop đạt kiểm tra spawn và IO, thiếu GPU. CP2 bị chặn vì Colab/Kaggle chưa thực thi được notebook trên GPU. [S1 dùng fixture chính thức](../../results/s1.json) với `valid: false`. Chưa có benchmark GPU thực tế.

### S2 — Cụm worker

CP3–CP4: matrix 12/12, shard 6000/6000, S2 public grader 29/30. Commit dự đoán `0f50219` có trước matrix. [Dự đoán](../../submission/s2/predictions.yaml), [FINDINGS](../../submission/s2/FINDINGS.md), [raw S2](../../results/s2) và [export S2](../../results/s2.json).

### S3 — Thiết kế scale

CP5: checker 19/19, S3 scripted 12/12. [Thông số](../../submission/s3/design.yaml), [thiết kế LogiX-VN](../../submission/s3/DESIGN.md), [CPU Deployment](../../submission/s3/manifests/cpu-deployment.yaml) và [GPU Deployment](../../submission/s3/manifests/gpu-deployment.yaml).

## 4. Quyết định kỹ thuật


## 5. Khó khăn và cách xử lý



## 6. Tự đánh giá

[Grader công khai](../../results/score_public.json) ghi 41/53 điểm script. Điểm TA chưa có.

Thông tin kiểm tra cho khai báo AI usage:

- ChatGPT hỗ trợ giải thích, debug và cung cấp gợi ý/code cho `demo_spawn.py`, `executors.py`, `shard.py` và `policy.py`.
- Codex đối chiếu prediction, raw evidence và FROZEN, hỗ trợ tính toán, nhập thông số CP5 đã được xác nhận, chuẩn bị manifest, sơ đồ, bảng số liệu, link và chạy validation.

## 7. Tài liệu tham khảo
