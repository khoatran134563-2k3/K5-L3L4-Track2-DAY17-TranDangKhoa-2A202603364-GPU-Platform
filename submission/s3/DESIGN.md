# LogiX-VN · Thiết kế phân loại ảnh kiện hàng

Thông số đã chọn và nguồn số liệu nằm trong [design.yaml](design.yaml).

## 1. Ứng dụng và tải

100 người dùng. Peak 100 RPS trong 4 giờ, off-peak 10 RPS trong 20 giờ. Trung bình 25 RPS, peak/average 4 và 2.160.000 request/ngày. SLO p95 đầu cuối 500 ms.


## 2. Nút thắt nằm ở đâu, và bạn biết bằng cách nào

- [Fixture S1](../../results/s1.json) ghi 2.500 ảnh/s, cold start 20 s và `valid: false`. Chưa có phép đo GPU thực tế.
- [Mô phỏng S2](../../results/s2.json) ghi p95 chờ 151 s với policy CPU và 2 s với policy queue.
- Công suất thiết kế CPU 50 RPS/replica và GPU 100 RPS/replica đều là giả định.



## 3. Sizing

| Tầng | Peak RPS | RPS/replica giả định | Target utilization | Replica min / peak | W trung bình | L = λW | Cold start | λ × cold start |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU preprocessing | 100 | 50 | 0,7 | 1 / 3 | 0,04 s | 4 | 5 s giả định | 500 lượt đến |
| GPU inference | 100 | 100 | 0,7 | 1 / 2 | 0,12 s | 12 | 20 s từ fixture | 2.000 lượt đến |

Replica peak = `ceil(λ × load_share / (X × ρ))`. Cả hai tầng có load share 1,0.

## 4. Kiến trúc (vẽ đi)

```mermaid
flowchart LR
    Client --> Gateway["API Gateway"]
    Gateway --> CPU["CPU Preprocessing"]
    CPU --> Queue["Request Queue"]
    Queue --> GPU["GPU Inference"]
    GPU --> Results["Result Storage / API"]
```

- CPU scale theo CPU utilization, GPU scale theo queue depth. Pre-scale trước peak và giới hạn thời gian nằm queue.



## 5. GPU: loại nào, bao nhiêu, chia sẻ thế nào

Tesla T4 dedicated, 1 GPU/replica và 1–2 GPU theo tải.



## 6. Manifest (đặt trong manifests/)

- [CPU Deployment](manifests/cpu-deployment.yaml) và [GPU Deployment](manifests/gpu-deployment.yaml) đều khởi tạo 1 replica.
- Manifest thiết kế dùng image placeholder, chưa triển khai trên cluster. GPU yêu cầu 1 GPU và node có nhãn `accelerator: tesla-t4`. Backend phải chỉ báo Ready sau khi tải và warm-up model thành công.

## 7. Khi nó hỏng

| Tình huống đã chọn | Phát hiện | Phản ứng |
|---|---|---|
| Queue ùn khi ảnh tăng đột biến | Queue depth và tuổi request cũ nhất tăng | Tăng replica GPU và giới hạn request đầu vào |
| GPU pod không tải được model | Readiness probe thất bại, lỗi tải model tăng | Restart pod lỗi, chuyển tải sang replica Ready |
| Ảnh mờ hoặc thiếu sáng | Tỷ lệ ảnh không hợp lệ tăng | Yêu cầu chụp lại hoặc chuyển sang kiểm tra thủ công |

## 8. Chi phí và một phương án rẻ hơn

- Giá giả định 0,35 USD/GPU-giờ. Biên min/peak cả ngày là 24/48 GPU-giờ.
- Lịch chạy `20 × 1 + 4 × 2 = 28 GPU-giờ/ngày`, tương đương 9,80 USD/ngày. `9,80 / 2.160.000 × 1.000 ≈ 0,004537 USD/1.000 request`, chỉ tính GPU.
- Một GPU cả ngày dùng 24 GPU-giờ, tiết kiệm 1,40 USD/ngày. Công suất mục tiêu 70 RPS so với peak 100 RPS.
