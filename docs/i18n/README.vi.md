# Trawl (Tiếng Việt)

[English](../../README.md) · **Tiếng Việt** · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [Português (Brasil)](README.pt-BR.md) · [한국어](README.ko.md)

> Bản dịch ngắn này được làm với sự trợ giúp của AI. Nếu bạn thấy chỗ nào dịch chưa đúng, hãy mở issue hoặc pull request. Bản tiếng Anh là bản đầy đủ và mới nhất.

**Một ngôn ngữ nhỏ để tìm quy luật trong các số nguyên.** Lặp lại một quy tắc, xem nó đi đến đâu, tìm các vòng lặp, tìm
số đầu tiên có một tính chất nào đó. Mọi số đều là số nguyên chính xác, lớn bao nhiêu cũng được. Vòng lặp chứng minh
được khi nó bị kẹt, một từ duy nhất phát hiện khi trạng thái lặp lại, và việc tìm kiếm có thể đoán rồi quay lui.
Một trình biên dịch gốc (qua C) giúp các cuộc tìm kiếm dài chạy nhanh.

## Thử trong 30 giây

```
git clone https://github.com/connabyss/trawl && cd trawl
pip install .
```

Lưu đoạn này thành `rivers.trawl`. Nó đi theo quy tắc x -> x + (tổng các chữ số của x)^2:

```
: flow dup 10 digsum dup * + ;
1 15 [ swap dup . flow swap 1 - ] drop drop
```

```
$ trawl run rivers.trawl
1 2 6 42 78 303 339 564 789 1365 1590 1815 2040 2076 2301
```

`trawl fast rivers.trawl` in ra đúng kết quả đó, nhưng biên dịch sang mã máy trước. Không muốn cài? Tải
[playground/index.html](../../playground/index.html) về và mở bằng trình duyệt (lần đầu nó tải Python cho trình duyệt,
Pyodide, nên cần internet). Bạn cần Python 3.10 trở lên, và gcc hoặc clang cho `trawl fast` và `trawl build`.

## Nó đến từ đâu: bài toán Erdős 727

[OEIS A343507](https://oeis.org/A343507) đến từ [bài toán Erdős 727](https://www.erdosproblems.com/727).
Daniel Mizrahi tìm ra chín số hạng đầu năm 2021, và bảng dừng ở đó suốt năm năm. Tháng 11 năm 2026, các tác tử Claude
(AI của Anthropic) do connabyss chỉ đạo đã tìm thêm ba số hạng a(10), a(11), a(12) bằng các cuộc tìm kiếm viết bằng C,
và mỗi số đều được kiểm tra lại bằng mã riêng. Biên tập viên OEIS đã xem xét và duyệt chúng ngày 15 tháng 11 năm 2026.
Cuộc tìm kiếm bằng Trawl cũng tái tạo được các số hạng này.

**Ai làm ra nó.** Trawl do các tác tử Claude thiết kế và viết, connabyss chỉ đạo. Cú pháp cốt lõi lấy từ Forth, và
[docs/PRIOR_ART.md](../PRIOR_ART.md) nói rõ phần nào vay mượn, phần nào mới.

## Tìm hiểu thêm

Định nghĩa đầy đủ ở [docs/SPEC.md](../SPEC.md), thư viện ở [docs/STDLIB.md](../STDLIB.md), và mọi thứ khác ở
[README tiếng Anh](../../README.md).
