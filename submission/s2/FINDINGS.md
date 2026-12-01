# S2 · Bảng số liệu và ghi chú phân tích

## Matrix và dự đoán

[Dự đoán](predictions.yaml) được commit tại `0f50219`. [Matrix trước sửa](../../results/s2/matrix_before_fix.json) đạt **8/12**. [Matrix sau sửa](../../results/s2/matrix.json) đạt **12/12** với **8 worker**. Ba ô processes và một ô W3 async đã chạy thành công sau sửa.

| Workload | Sequential sau sửa | Threads dự đoán → đo | Processes dự đoán → đo | Async dự đoán → đo |
|---|---:|---:|---:|---:|
| W1 | 3,149 s | 1,00 → 0,47× | 0,50 → 2,71× | 0,50 → 0,51× |
| W2 | 4,510 s | 2,00 → 12,84× | 1,00 → 5,26× | 0,50 → 0,86× |
| W3 | 7,078 s | 2,00 → 8,14× | 2,00 → 5,50× | 1,00 → 7,94× |


## Scaling W1 processes

| Worker | Thời gian | Speed-up | Hiệu suất | Đo − fit |
|---:|---:|---:|---:|---:|
| 1 | 2,7821 s | 1,000× | 100,0% | 0 s |
| 2 | 1,6160 s | 1,722× | 86,1% | −0,160 s |
| 4 | 1,1355 s | 2,450× | 61,3% | −0,138 s |
| 8 | 1,2312 s | 2,260× | 28,2% | +0,209 s |

Từ [raw scaling](../../results/s2/scale_w1_processes.json), `S(n) = T(1)/T(n)` và hiệu suất là `S(n)/n`. Fit bình phương tối thiểu `T(n)/T(1) = 1/n + s(1−1/n)` cho `s = 0,27685`. Tám worker chậm hơn bốn **8,42%**.



## Sharding

[Raw shard](../../results/s2/shard.json) ghi số kiện theo rank **1513 / 1485 / 1464 / 1538**, xử lý đúng một lần **6000/6000**, mất/trùng **0/0**, imbalance **1538/1500 = 1,02533×**.



## Autoscaling

[CPU raw](../../results/s2/autoscale_cpu_sim.json) và [queue raw](../../results/s2/autoscale_queue_sim.json) cùng seed **1719**, cold start **20 s từ fixture**, phục vụ **1856 task** mỗi lượt.

| Chỉ số | CPU | Queue | Thay đổi tương đối theo CPU |
|---|---:|---:|---:|
| p95 wait | 151 s | 2 s | −98,68% |
| SLO violation | 94,56% | 4,47% | −95,27% |
| Worker-seconds | 236 | 1280 | +442,37% |
| Simulated cost | 27586,6 | 1308,4 | −95,26% |



[Kết quả S2 tổng hợp](../../results/s2.json)
