# topobound-lab

Kiểm chứng số học chính xác (Fraction) con số trong abstract
"TopoBound: From Pixel Proximity to Path Topology for Vision-Language
Reasoning on Dense Maps" (arXiv:2612.46826, Yixuan Wang, Pengyang
Wang, nộp 29/12/2026). Chỉ đọc abstract chính thức nên không chạy
VLM/benchmark gốc; lab tính xem con số in ra tự hàm ý điều gì và phần
nào abstract để trống.

## Abstract nói gì

Phân tích kết nối mạng và lập tuyến hợp lệ trên bản đồ đô thị 2D dày
đặc vướng lệch pha giữa độ gần pixel 2D và tô-pô đường đi 1D. VLM gần
đây dùng zoom cục bộ, công cụ ngoài hoặc RL hậu huấn luyện nhưng vẫn
kẹt hai nút thắt: bộ mã hóa thị giác gộp đặc trưng theo độ gần pixel
thay vì kết nối thật, và hậu huấn luyện theo kết quả cho phản hồi
đồng đều nên một bước sai làm hỏng cả tuyến, tước gradient hiệu quả
và phạt cả phán đoán kết nối đã đúng. TopoBound gồm: chú ý xuyên
phương thức nội tại để tập trung vùng cục bộ + mặt nạ mềm tô-pô
(TopoMask) trước khi mã hóa để làm yếu cấu trúc không kết nối, dựng
lại khung dày thành đồ thị con thị giác thưa làm nổi đường kết nối;
trên các đồ thị con đó, process supervised fine-tuning ổn định khám
phá khởi đầu lạnh và Topo-GRPO định tuyến tín hiệu kiểm chứng đồ thị
xác định tới đúng đoạn quyết định tương ứng. Kết quả duy nhất có số:
accuracy lập tuyến tăng **tối đa 35,9 điểm phần trăm** trên các
benchmark công khai, vượt mô hình mã nguồn mở và đóng chủ lưu, với
"tổng quát zero-shot mạnh" sang sơ đồ ống công nghiệp khác miền. Code
"sẽ công khai sớm".

Abstract không in: tên/số benchmark, tên/cỡ mô hình nền và mô hình so
sánh, accuracy tuyệt đối của bất kỳ hệ nào, số tuyến/mẫu, gain trung
bình hay từng benchmark, ablation ba thành phần, bất kỳ con số nào
cho miền ống công nghiệp, độ phân tán, hay chi phí tính toán.

## Phát hiện

- **Đúng một con số cho bốn khẳng định.** Tăng accuracy, vượt mô hình
  mở, vượt mô hình đóng, tổng quát khác miền — abstract chỉ gắn số
  cho khẳng định đầu, và đó là một cực đại ("up to"). Ba khẳng định
  còn lại không có biên, không tên đối thủ, không số.
- **Nơi đạt +35,9 điểm, baseline tối đa 64,1%.** Accuracy cuối tương
  thích với abstract trải từ 35,9% tới 100%: hệ vẫn hỏng gần hai phần
  ba tuyến và hệ hoàn hảo đều khớp câu chữ. Không accuracy tuyệt đối
  thì không biết TopoBound đang ở đâu trên thang đó.
- **Cùng 35,9 điểm, ý nghĩa đổi theo nền.** Nền 10%→45,9% là 4,59x
  nhưng chỉ cắt 359/900 ≈ 39,9% lỗi; nền 50%→85,9% cắt 71,8% lỗi;
  nền 60%→95,9% cắt 89,75% lỗi. Con số điểm phần trăm che mất cả hai
  đầu: tỉ lệ nhân và phần lỗi còn lại.
- **"Up to" là max trên lưới không in.** Nếu có 4 benchmark, một cái
  +35,9 và ba cái còn lại +5 điểm thì trung bình là 12,725 điểm; còn
  lại +0 thì trung bình 8,975 điểm. Abstract không cho số benchmark
  nên không chặn được khoảng cách max–trung bình.
- **Mẫu số ẩn.** Chênh lệch đúng 35,9 điểm giữa hai tỉ lệ cùng n
  tuyến đòi n là bội của 1.000 (359 là số nguyên tố, 359/1000 tối
  giản); benchmark nhỏ hơn nghĩa là 35,9 đã làm tròn từ số đếm không
  in. Độ bất định cũng không tính được: đồ chơi p=0,5, SE chênh lệch
  ≈7,07 điểm ở n=100/ben nhưng chỉ ≈2,24 điểm ở n=1.000/ben.
- **Ba thành phần, không ablation.** TopoMask, process SFT và
  Topo-GRPO được nêu như một gói; chia đều đồ chơi mỗi phần ≈11,97
  điểm, nhưng (35,9, 0, 0) cũng khớp abstract. Không biết phần nào
  mang gain, phần nào có thể bỏ.
- **Nút thắt thứ hai tự nó định lượng được (đồ chơi).** Nếu mỗi bước
  đúng 95% và tuyến 20 bước, chấm theo kết quả chỉ thưởng
  0,95^20 ≈ 35,8% tuyến; giám sát theo quá trình chấm được 20 đoạn
  quyết định thay vì 1 tín hiệu. Đây là lý do cơ chế của bài hợp lý —
  nhưng abstract không in độ dài tuyến hay accuracy từng bước để kiểm
  chứng mức độ thật.
- **Khẳng định tổng quát mạnh nhất có ít số nhất.** "Strong zero-shot
  generalization" sang sơ đồ ống công nghiệp: không accuracy, không
  baseline, không số sơ đồ. Vượt mô hình đóng "chủ lưu" cũng vậy —
  biên 0,1 điểm và biên 20 điểm đều là "surpassing".

## Chạy

```bash
python3 -m unittest -v
python3 benchmark.py
```

Thư viện chuẩn thuần (Fraction), không phụ thuộc ngoài.

## English summary

Exact-arithmetic audit of the single number in the TopoBound abstract
(arXiv:2612.46826): route-planning accuracy improves "by up to 35.9
percentage points". The lab shows the baseline where that maximum
lands was at most 64.1%, final accuracy anywhere in [35.9%, 100%] is
compatible with the text, the same gain cuts 39.9% of errors from a
10% baseline but 89.75% from 60%, "up to" over an unprinted benchmark
count leaves the mean unbounded below the headline, an exact 35.9pp
difference needs a route count that is a multiple of 1000, and the
three named components have no ablation while the cross-domain
generalization claim carries no number at all.
