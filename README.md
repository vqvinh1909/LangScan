# LangScan — bôi đen là tra từ: Trung · Nhật · Hàn · Anh

Phiên bản hiện tại: **2.2.0** — xem [CHANGELOG.md](CHANGELOG.md).
Muốn hiểu app được làm ra thế nào và vì sao: [HUONG_DAN_TAO_APP.md](HUONG_DAN_TAO_APP.md).

> **Chỉ chạy trên Windows 10/11.** Bản cài đặt không cần Python; chạy từ mã nguồn thì cần Python 3.9+. Chưa hỗ trợ macOS và Linux.

Bôi đen chữ ở bất kỳ đâu trên Windows (PDF, trình duyệt, Word, Zalo…), bấm **Ctrl+Alt+D** → popup hiện ngay cạnh con trỏ. App tự nhận ra đó là tiếng Trung, Nhật, Hàn hay Anh rồi tra đúng từ điển.

| | Phiên âm | Nghĩa | Cấp độ | Đưa về dạng gốc |
|---|---|---|---|---|
| **Trung** | pinyin có dấu thanh, tô màu theo thanh | **tiếng Việt** + tiếng Anh | HSK 1–6 | tách từ |
| **Nhật** | kana + romaji | tiếng Anh + **dịch Việt online** | JLPT N5–N1 | 食べました → 食べる |
| **Hàn** | phiên âm Latin | tiếng Anh + **dịch Việt online** | — | 일해요 → 일하다 |
| **Anh** | IPA | **tiếng Việt** (118.000 từ, offline) | CEFR A1–C2 · **IT** | studying → study |

Kèm theo: nút ▶ phát âm từng từ và cả câu, nghĩa từng chữ Hán trong từ tiếng Nhật, câu ví dụ cho từ tiếng Anh, và với tiếng Hàn thì hiện luôn phần Hán tự cùng nghĩa tiếng Việt của nó — 은행 → 銀行 → ngân hàng.

---

## Vì sao Trung/Anh có nghĩa Việt offline mà Nhật/Hàn thì không

Tiếng Trung có CVDICT (119.000 mục Trung–Việt) và tiếng Anh có bộ dữ liệu 118.000 từ Anh–Việt, đều giấy phép mở, nên tra offline được. Nhật và Hàn không có bộ tương đương chất lượng, nên app dùng:

- **Nghĩa tiếng Anh offline** — hiện ngay lập tức, chính xác, từ JMdict (Nhật) và kengdic (Hàn)
- **Một dòng tiếng Việt dịch online** — tự động lưu cache vào `data/vi_cache.db`, nên từ nào tra rồi thì lần sau hiện ngay cả khi mất mạng

Cơ chế dịch online này cũng đỡ cho tiếng Anh: từ điển Anh–Việt offline dựa trên nguồn khá cũ nên thiếu thuật ngữ IT hiện đại. Từ nào không có, app tự dịch online rồi cache lại.

### Từ điển thuật ngữ IT

Dịch máy xử lý thuật ngữ chuyên ngành rất tệ — nó dịch `offline` thành "ngoại tuyến", đúng từ điển nhưng sai ngữ cảnh nghề. Nên `data/it_terms.tsv` chứa hơn 250 thuật ngữ Linux / mạng / bảo mật / cloud / DevOps / Active Directory với giải thích tiếng Việt đúng cách dân trong ngành nói, **được ưu tiên hơn từ điển thường** và có huy hiệu `IT`:

```
offline        → không kết nối mạng; ở chế độ rời mạng
load balancer  → bộ cân bằng tải - chia lưu lượng cho nhiều máy chủ
idempotent     → gọi nhiều lần cho kết quả như gọi một lần
```

Bắt được cả cụm nhiều từ (`load balancer`, `high availability`, `infrastructure as code`). Muốn thêm từ thì mở `data/it_terms.tsv` bằng Notepad, viết thêm một dòng theo dạng `thuật_ngữ<Tab>nghĩa<Tab>ghi chú`, lưu lại rồi khởi động lại app.

### Thuật ngữ chuyên ngành 4 thứ tiếng

Thư mục `data/terms/` có các bộ thuật ngữ **Anh · Trung · Nhật · Hàn → Việt** theo ngành:

| File | Ngành | Ví dụ |
|---|---|---|
| `it.tsv` | IT | server · 服务器 · サーバー · 서버 → máy chủ |
| `kinhte.tsv` | Kinh tế – tài chính – xuất nhập khẩu | balance sheet · 资产负债表 · 貸借対照表 · 대차대조표 → bảng cân đối kế toán |
| `ykhoa.tsv` | Y khoa | myocardial infarction · 心肌梗死 · 心筋梗塞 · 심근경색 → nhồi máu cơ tim |
| `kythuat.tsv` | Kỹ thuật – sản xuất – nhà máy | production line · 生产线 · 生産ライン · 생산 라인 → dây chuyền sản xuất |
| `theduc.tsv` | Thể thao – dinh dưỡng – phục hồi | progressive overload · 渐进超负荷 → tăng tải tiến triển |
| `phapluat.tsv` | Pháp luật | force majeure · 不可抗力 → bất khả kháng |
| `xaydung.tsv` | Xây dựng | reinforced concrete · 钢筋混凝土 → bê tông cốt thép |
| `marketing.tsv` | Marketing | conversion rate · 转化率 → tỷ lệ chuyển đổi |
| `logistics.tsv` | Logistics – vận tải – xuất nhập khẩu | freight forwarder · 货运代理 → công ty giao nhận |
| `giaoduc.tsv` | Giáo dục | academic credit · 学分 → tín chỉ |
| `moitruong.tsv` | Môi trường – năng lượng | carbon neutrality · 碳中和 → trung hoà carbon |
| `camera.tsv` | Camera giám sát – nhiếp ảnh | network video recorder · 网络硬盘录像机 → đầu ghi hình IP (NVR) |
| `truyentranh.tsv` | Truyện tranh – truyện tu tiên | Foundation Establishment · 筑基 → Trúc Cơ |
| `viettat.tsv` | Từ viết tắt (văn phòng, chat, kinh doanh, công nghệ, đơn vị...) | ASAP → càng sớm càng tốt · KPI → chỉ số đánh giá hiệu quả |

- Thuật ngữ nhiều chữ hiện thành một thẻ riêng có **nhãn ngành** (thay cho các mảnh bị tách lẻ), kèm từ tương đương ở 3 thứ tiếng còn lại.
- Thuật ngữ trùng một từ thường (服务器) thì nghĩa chuyên ngành thêm lên đầu, kiểu `[IT] máy chủ`, không che nghĩa thường.
- Gõ tiếng Việt (có dấu hay không dấu) tra ngược ra thuật ngữ: `nhồi máu cơ tim` → 心肌梗死 / 心筋梗塞 / 심근경색.

Đây là **bản khởi đầu do máy soạn** (khoảng 1.800 thuật ngữ và từ viết tắt; 4 ngành đầu có đủ Anh · Trung · Nhật · Hàn, các ngành sau chỉ Anh · Trung), nên nhờ người trong ngành rà lại trước khi tin dùng; phần y khoa chỉ để đọc tài liệu, không thay ý kiến bác sĩ. Thêm hay sửa: mở file bằng Notepad, mỗi dòng `Anh<Tab>Trung<Tab>Nhật<Tab>Hàn<Tab>Việt<Tab>ghi chú` (cột nào trống cũng được, nhiều cách viết thì ngăn bằng `/`), lưu rồi khởi động lại app. Thêm ngành mới: tạo thêm một file `.tsv` trong thư mục đó.

Không thích dòng dịch máy thì mở `langscan.py` sửa `TRANSLATE_VI = False`.

---

## Cài đặt nhanh: file cài đặt (không cần Python)

Tải `LangScan-Setup-2.2.0.exe` ở mục Releases, chạy rồi bấm Next. App cài vào `%LOCALAPPDATA%\Programs\LangScan`, không cần quyền admin, đã kèm sẵn từ điển cả 4 thứ tiếng (kể cả tiếng Nhật). Tick "Khởi động cùng Windows" thì Windows hỏi quyền admin một lần để tạo task.

Windows có thể hiện cảnh báo SmartScreen ("Windows protected your PC") vì file chưa được ký số. Bấm **More info → Run anyway**.

Kiểm tra sau khi cài: Start menu → **Kiem tra LangScan (selftest)**, rồi mở `data\selftest.txt` trong thư mục cài. Mỗi dòng phải là `[OK]`.

### Tự đóng gói

```
pip install pyinstaller
python build.py
```

Ra `dist\LangScan\LangScan.exe` (chạy thẳng được, không cần cài). Nếu máy có [Inno Setup 6](https://jrsoftware.org/isdl.php) thì ra thêm `dist\LangScan-Setup-x.y.z.exe`. Đổi số phiên bản ở `version.py` (app và file cài đặt dùng chung).

## Cài đặt từ mã nguồn (làm 1 lần)

1. Cài Python 3.9+ : https://www.python.org/downloads/ — nhớ tick **"Add Python to PATH"**
2. Nháy đúp **`setup.bat`**, trả lời 3 câu hỏi:
   - Cài từ điển tiếng Nhật? → `y` nếu bạn học tiếng Nhật (tải ~75MB, một lần duy nhất)
   - jieba → cứ để nó chạy, lỗi cũng không sao
   - Bật khởi động cùng Windows? → tuỳ bạn

Từ điển Trung, Hàn và Anh đã kèm sẵn trong `data/`. Riêng từ điển Nhật nằm trong gói pip `jamdict-data` nên phải cài qua mạng.

Cài tiếng Nhật sau cũng được — nháy đúp **`caidat_tiengnhat.bat`**. Nó tải ~54MB rồi giải nén thành ~310MB trong `data/jamdict.db`.

**Vì sao có file cài riêng:** gói `jamdict-data` trên PyPI bị lỗi khi cài bằng pip trên Windows — nó tự giải nén file `.db` ngay trong lúc pip đang đọc gói, rồi báo `WinError 32: file đang bị tiến trình khác dùng`. Lỗi của gói đó, không phải của máy bạn. File `caidat_tiengnhat.bat` đi vòng: tải thẳng gói về, rút file `.db` ra, giải nén vào `data/`.

## Chạy

| File | Kiểu chạy |
|---|---|
| **`run_hidden.bat`** | Chạy ngầm, không cửa sổ nào. Dùng hằng ngày. |
| `run.bat` | Có console để xem log khi nghi có lỗi. |

Có **icon chữ V (nền tre xanh) ở khay hệ thống** (góc phải taskbar, có thể phải bấm mũi tên `^`). Chuột phải để tra từ, bật/tắt autostart, mở thư mục, xem log, thoát.

| Phím tắt | Tác dụng |
|---|---|
| `Ctrl+Alt+D` | Tra phần bôi đen, **tự nhận diện ngôn ngữ** |
| `Ctrl+Alt+C` | Ép tra tiếng Trung |
| `Ctrl+Alt+J` | Ép tra tiếng Nhật |
| `Ctrl+Alt+K` | Ép tra tiếng Hàn |
| `Ctrl+Alt+E` | Ép tra tiếng Anh |
| **Nhấn đúp `Ctrl`** | **Mở cửa sổ gõ tay để tra từ** (hai chiều) |
| `Ctrl+Alt+S` | Cũng mở cửa sổ đó — giữ làm đường dự phòng |
| `Ctrl+Alt+B` | **Dịch rồi dán đè**: đổi chữ đang bôi đen thành bản dịch ngay tại chỗ |
| `Ctrl+Alt+X` | **Chụp một vùng màn hình rồi đọc chữ** (OCR) |
| `Ctrl+Alt+Z` | **Chụp lại đúng vùng vừa khoanh** — đọc phụ đề video, game, tài liệu cuộn: chữ đổi nhưng chỗ không đổi |
| `Esc` | Đóng popup |
| `Ctrl+Alt+Q` | Thoát chương trình |

**Vì sao cần phím ép:** chữ Hangul và kana thì máy nhận ra chắc chắn, nhưng một cụm **toàn Kanji** như 日本語 thì tiếng Trung và tiếng Nhật viết giống hệt nhau. App mặc định đoán là tiếng Trung; gặp câu tiếng Nhật toàn Kanji thì bấm `Ctrl+Alt+J`.

## Cửa sổ tra từ hai chiều

Không phải lúc nào cũng có sẵn chữ để bôi đen. **Nhấn phím `Ctrl` hai lần liên tiếp** (kiểu Google Dịch trên máy tính) để mở ô gõ tay — hoặc `Ctrl+Alt+S`, hoặc chuột phải icon khay → "Cua so tra tu".

Nhấn đúp Ctrl **không đụng** vào các thao tác quen thuộc: Ctrl+C rồi Ctrl+V liên tiếp sẽ không làm cửa sổ nhảy ra, vì app chỉ tính khi Ctrl được bấm **một mình**, không kèm phím nào khác. Hai lần bấm phải cách nhau dưới 0,4 giây.

Thấy vướng thì mở `langscan.py` sửa `DOUBLE_CTRL_SEARCH = False`, lúc đó chỉ còn `Ctrl+Alt+S`. Muốn chỉnh độ nhạy thì sửa `DOUBLE_TAP_GAP`. Ngay dưới ô nhập có thanh chọn **ngôn ngữ nguồn ⇄ ngôn ngữ đích**, kiểu Google Dịch:

| Cặp | Gõ vào | Ra |
|---|---|---|
| `Việt → Trung` | `chào` | 你好, 招呼, 施礼 |
| `Việt → Anh` | `ngân hàng` | bank, banking |
| `Trung → Việt` | `银行` hoặc `yinhang` | ngân hàng |
| `Nhật → Việt` | `食べる` | to eat + dịch Việt |
| `Hàn → Việt` | `일해요` | 일하다 - to work |
| `Anh → Việt` | `deploy` | triển khai |
| `Trung → Việt` | `wo shi xuesheng` | 我 · 是 · 学生 (tách câu pinyin) |
| `Nhật → Việt` | `tabemashita`, `tokyo` | 食べる, 東京 (gõ romaji) |
| `Hàn → Việt` | `annyeonghaseyo` | 안녕하세요 (gõ phiên âm Latin) |

**Gõ phiên âm thay cho chữ gốc**: chọn nguồn Trung / Nhật / Hàn rồi gõ pinyin, romaji hay phiên âm Latin tiếng Hàn đều được. Để nguồn **Tự động** thì app chỉ thử đọc như romaji / phiên âm Hàn khi chữ đó không phải từ tiếng Anh. Romaji bỏ trường âm vẫn nhận (`tokyo`, `gakko`); phiên âm Hàn nhận cả kiểu chuẩn (`gamsahamnida`) lẫn kiểu cũ (`kamsahamnida`).

**Di chuyển và chỉnh cỡ popup**: giữ chuột vào chỗ trống ở thanh trên, thanh chọn ngôn ngữ hoặc dòng chữ nhỏ dưới cùng rồi kéo để di chuyển. Kéo góc **◢** ở dưới bên phải để phóng to, thu nhỏ. Cỡ đã chỉnh được nhớ cho các lần sau (lưu ở `data/popup.json`, xoá file này để về cỡ mặc định).

**Dán cả câu thì nó dịch cả câu**, popup chỉ hiện bản dịch cho gọn. Muốn xem nghĩa từng từ thì bấm **Xem từng từ** ngay dưới bản dịch. Ô nhập cao 2 dòng, Shift+Enter xuống dòng, Enter là dịch.

```
我每天在银行工作，也学习汉语。
→ DỊCH CẢ CÂU: Tôi làm việc ở ngân hàng mỗi ngày và cũng học tiếng Trung.
→ NGHĨA TỪNG TỪ: 我 · 每天 · 在 · 银行 · 工作 · 学习 · 汉语
```

Phần dịch câu **cần mạng** (dùng API dịch máy) và được cache lại. Phần tra từ vẫn offline như cũ. Dịch sang đúng ngôn ngữ bạn chọn ở ô đích — chọn `Việt → Trung` rồi gõ câu tiếng Việt thì ra câu tiếng Trung.

**Dịch rồi dán đè (`Ctrl+Alt+B`):** gõ tiếng Việt trong ô chat hay email, bôi đen rồi bấm phím, chữ đó đổi thành bản dịch ngay tại chỗ. Chọn dịch sang Trung / Anh / Nhật / Hàn ở menu icon khay (mặc định là Anh). Bôi đen chữ nước ngoài thì đổi thành tiếng Việt. Có khóa AI thì dùng AI trước. Không ưng thì `Ctrl+Z`. Nếu bạn chuyển sang cửa sổ khác trong lúc chờ, app không dán mà chép sẵn bản dịch vào clipboard.

**Dịch hay hơn bằng AI (tuỳ chọn):** dịch máy miễn phí đôi khi vẫn hiểu sai ngữ cảnh. Chuột phải icon khay → **Dịch câu bằng AI** → nhập khóa của một hay nhiều dịch vụ, đều có gói miễn phí: Gemini ([aistudio.google.com/apikey](https://aistudio.google.com/apikey)), Groq ([console.groq.com/keys](https://console.groq.com/keys)). Từ đó dòng dịch hiện bản dịch máy trước, vài giây sau thay bằng bản AI (ghi chú *"dịch bởi Gemini"*...), có kèm thuật ngữ chuyên ngành khớp trong câu. App thử Gemini trước, lỗi hay hết lượt thì sang Groq; cả hai đều không được thì giữ bản dịch máy. Khóa lưu ở `data/gemini.json` trên máy bạn; nhập ô trống để xóa. Chỉ áp dụng khi dịch sang tiếng Việt.

**Mất mạng thì sao:** có mạng app dùng Bing Dịch (lỗi thì sang Google); mất mạng thì dòng dịch cả câu tự chuyển sang **bộ dịch offline** chạy trên máy (Argos Translate) và ghi chú *"dịch offline"*. Bộ này kém Google rõ rệt — Trung / Nhật / Hàn còn phải dịch vòng qua tiếng Anh — nên chỉ để nắm ý. Câu nào đã dịch online trước đó thì vẫn hiện bản Google (đã lưu). Bộ dịch offline không gói sẵn: chuột phải icon khay → **Tải bộ dịch offline** (~380MB, chiều Anh / Trung / Nhật / Hàn → Việt), hoặc chạy `python offline_mt.py download`.

Ô đích quyết định kết quả ra thứ tiếng nào, kể cả khi nguồn để **Tự động**. Gõ `chào` với đích `Anh` ra `hello, greet`; đổi đích sang `Trung` thì ra `你好, 招呼`.

Nút **⇄** ở giữa đảo chiều. Đổi ngôn ngữ là tra lại ngay, không cần bấm Enter. Cặp đang chọn được nhớ cho lần mở sau.

Để nguồn là **Tự động** thì app tự đoán — dùng hằng ngày là đủ. Chọn tay khi nó đoán sai, hay gặp nhất với mấy từ nằm giữa hai thứ tiếng: `chào` vừa là tiếng Việt vừa đọc được như pinyin `chao`; `song`, `ban`, `dang` vừa là từ tiếng Anh vừa là pinyin.

Tra ngược (Việt → tiếng khác) quét thẳng phần nghĩa tiếng Việt có sẵn trong từ điển nên **chạy offline**. Gõ không dấu cũng được: `ngan hang`, `tuong lua`, `may chu`. Pinyin thì gõ kiểu nào cũng nhận — liền, cách, có số thanh điệu hay có dấu; gõ dở `yinh` cũng gợi ý.

Kết quả xếp theo độ phổ biến: từ có trong HSK/CEFR lên trước, chữ đơn hiếm đẩy xuống cuối. Nên `chào → 你好` chứ không phải mấy chữ cổ như 匑, 喏.

### Việt → Nhật / Hàn (đi đường vòng)

Không tồn tại từ điển Việt–Nhật hay Việt–Hàn mã nguồn mở đủ tốt. Nên app bắc hai cây cầu:

1. **Qua Hán tự** — `ngân hàng` → 银行 (Trung) → 銀行 (Nhật) / 은행 (Hàn). Đây là đường chính xác nhất, ăn đứt dịch máy, và chỉ chạy được vì bạn học cả ba thứ tiếng cùng lúc.
2. **Qua tiếng Anh** — `ngân hàng` → `bank` → 銀行 / 은행. Dùng cho từ thuần, không có Hán tự.

Mỗi kết quả ghi rõ nó đến qua cầu nào. Kết quả có Hán tự trùng với từ tiếng Trung được xếp lên đầu vì đó là tín hiệu chắc chắn nhất.

Từ Hán–Việt (`ngân hàng`, `thư viện`, `cảm ơn`, `máy tính`) ra rất chuẩn. Từ thuần Việt (`nước`, `ăn`) thì kém hơn — phải đi qua tiếng Anh, mà tiếng Anh lại đa nghĩa. Nên coi đây là gợi ý để tra tiếp, đừng tin tuyệt đối.

Lần tra ngược **đầu tiên** mất khoảng 10 giây để dựng chỉ mục (thanh trạng thái sẽ báo). Chỉ mục lưu vào `data/reverse_*.pickle`, những lần sau tra tức thì.

## Chụp màn hình rồi tra (OCR)

Bấm **Ctrl+Alt+X**, màn hình mờ đi, kéo chuột khoanh vùng có chữ. Thả chuột là app đọc chữ trong đó rồi hiện popup y như khi bôi đen.

**Chụp lại vùng cũ — `Ctrl+Alt+Z`:** chụp lại đúng vùng vừa khoanh, không phải khoanh lại. Hợp để đọc phụ đề video, hội thoại trong game, tài liệu cuộn trang. Popup cũ tự đóng trước khi chụp (để không che chữ), viền vàng nháy quanh vùng cho biết vừa chụp chỗ nào. App nhớ vùng này cả khi tắt mở lại; chưa khoanh lần nào thì phím này mở chế độ khoanh như `Ctrl+Alt+X`.

Dùng cho chỗ không bôi đen được: **ảnh, PDF scan, video, game, phần mềm vẽ giao diện bằng đồ hoạ**. Đây chính là lỗ hổng còn lại của cách bôi đen — giờ bịt được.

Có hai cách cài, chọn một:

| | Cài gì | Mất bao lâu | Đọc được |
|---|---|---|---|
| **`caidat_ocr_nhanh.bat`** | gói pip RapidOCR, ~36MB | **~1 phút**, không cần quyền admin | Trung + Anh |
| `caidat_ocr.bat` | gói ngôn ngữ của Windows | 10–20 phút, cần quyền admin | Trung + Nhật + Hàn + Anh |
| Tesseract (xem dưới) | `winget install UB-Mannheim.TesseractOCR` | ~1 phút | **Việt** |

Học tiếng Trung là chính thì dùng bản nhanh là đủ. Cần đọc chữ Nhật/Hàn trong ảnh mới phải chờ bản đầy đủ.

Cài cả hai cũng được — app ưu tiên RapidOCR cho Trung/Anh (nhanh hơn) và dùng OCR của Windows cho Nhật/Hàn.

Kiểm tra sau đó: `python ocr.py` in ra những thứ tiếng đọc được.

App tự đoán vùng chụp là tiếng gì: nó thử đọc bằng từng thứ tiếng rồi chọn kết quả nào ra đúng loại chữ nhất. Chụp chữ Hán thì thử tiếng Trung và Nhật, xem bên nào ra nhiều chữ hợp lý hơn.

Nếu máy bạn đã cài sẵn Tesseract thì app cũng dùng được, coi như phương án dự phòng thứ ba.

**Chụp chữ tiếng Việt:** RapidOCR chỉ biết chữ Trung và Anh, còn OCR có sẵn của Windows không hỗ trợ tiếng Việt, nên chữ Việt dùng **Tesseract** với dữ liệu tiếng Việt (`data/tessdata/vie.traineddata`). Bản cài bằng file Setup đã gói sẵn Tesseract, không phải cài gì thêm. Chạy từ mã nguồn thì cài Tesseract một lần:

```
winget install UB-Mannheim.TesseractOCR
```

Có Tesseract thì chụp "Đã sửa:" ra đúng "Đã sửa:" (không có thì ra "Dasta:"). Chữ Việt đọc mất khoảng 2–4 giây; chữ Anh / Trung vẫn nhanh như cũ vì app chỉ đọc thêm bằng Tesseract khi chữ không phải tiếng Anh rõ ràng.

**Tiếng Việt gõ không dấu:** `toi di hoc`, `ngan hang`, `tuong lua` được nhận là tiếng Việt chứ không bị coi là tiếng Anh nữa. Cụm đọc được cả hai kiểu (`xin chao`, `ni hao`) thì app hiện cả cách đọc pinyin lẫn cách hiểu tiếng Việt.

Chụp một vùng mất khoảng 2 giây để đọc chữ. Vùng càng nhỏ càng nhanh — khoanh đúng câu cần tra, đừng chụp cả màn hình. Vùng chữ nhỏ thì app tự phóng to trước khi đọc, nên chụp chữ bé vẫn ra.

**Nếu nó đọc nhầm sang chỗ khác trên màn hình:** đó là do tỉ lệ hiển thị của Windows (125%, 150%). tkinter báo toạ độ theo hệ 100% còn ảnh chụp là điểm ảnh thật, nên khoanh một đằng chụp một nẻo. App đo tỉ lệ này lúc chụp lần đầu và bù lại — bản từ 2026-09-10 trở đi đã xử lý.

## Khởi động cùng Windows

Bật: `install_autostart.bat`, hoặc trả lời `y` ở bước 4 của `setup.bat`, hoặc tick trong menu icon khay. Tắt: `uninstall_autostart.bat`.

Cơ chế: tạo task `LangScan` trong Task Scheduler, chạy lúc đăng nhập với **quyền thường**, kể cả khi laptop dùng pin (máy đã bật từ bản cũ: tắt rồi bật lại trong menu khay để áp dụng). App không chạy quyền admin vì file của nó nằm ở thư mục người dùng ghi được; cái giá là **phím tắt không ăn khi bạn đang ở trong app chạy quyền admin**. Lúc bật/tắt Windows hỏi UAC một lần để tạo/xoá task, bấm Yes.

Bản cũ tên `ChineseScan` sẽ tự được gỡ khi bạn cài autostart lần này.

Kiểm tra trạng thái: `python autostart.py status`

Chỉ một bản chạy tại một thời điểm — mở thêm lần nữa thì bản thứ hai tự thoát.

---

## Khi có gì đó không chạy

Nháy đúp **`chandoan.bat`**. Nó kiểm tra lần lượt: Python, thư viện nào thiếu, file từ điển nào thiếu, thử tra thật bốn thứ tiếng, và thử từng nguồn dịch online. Đọc cột `[OK]` / `[THIEU]` là biết hỏng ở đâu.

Hai lỗi hay gặp nhất:

- **Tiếng Nhật không ra gì** — chưa cài từ điển Nhật. Nháy đúp **`caidat_tiengnhat.bat`**, chờ tải ~54MB, xong thoát app (Ctrl+Alt+Q) và mở lại.
- **Tiếng Nhật/Hàn không có nghĩa tiếng Việt, hoặc không dịch được câu** — hai việc này cần mạng. Mục 5 của `chandoan.bat` cho biết mạng của bạn có chặn các dịch vụ dịch không. Phần tra từ Trung và Anh vẫn chạy offline bình thường.

## Lưu ý

- Cách lấy chữ: app giả lập `Ctrl+C` rồi đọc clipboard, sau đó **trả clipboard về nguyên trạng**. Chỗ nào không copy được (ảnh, PDF scan) thì không tra được — chỗ đó cần OCR.
- **Riêng tư:** khi dịch cả câu và khi nghe phát âm, chữ bạn bôi đen hoặc chụp được gửi lên dịch vụ ngoài: Bing (nguồn dịch chính), Google và MyMemory nếu Bing lỗi, và Gemini / Groq nếu bạn đã nhập khóa của dịch vụ đó. Bản dịch lưu nguyên văn ở `data/vi_cache.db`, âm thanh ở `data/audio/`. Đừng bấm phím tắt trên mật khẩu hay tài liệu mật; tra từng từ Trung/Anh **có trong từ điển** thì không gửi đi; từ không có trong từ điển (và mọi từ Nhật/Hàn) thì có, để dịch sang tiếng Việt.
- Phát âm dùng gTTS (cần mạng), mp3 cache ở `data/audio/`.
- Tiếng Hàn: kengdic là từ điển cộng đồng, nghĩa tiếng Anh đôi khi cộc lốc hoặc viết hoa lộn xộn. Phần chia động từ (`일해요` → `일하다`) dùng quy tắc đơn giản, không phải bộ phân tích hình thái đầy đủ, nên vài trường hợp hiếm sẽ trượt.
- Dòng "Hán tự = …" của tiếng Hàn là **nghĩa** của chữ Hán đó, không phải âm Hán–Việt. Ví dụ 每日 hiện "hàng ngày" chứ không phải "mỗi nhật".
- Tiếng Anh: bôi đen cả câu thì app bỏ qua các từ chức năng (the, of, is…) cho đỡ rối. Bôi đúng một từ trong số đó thì vẫn tra bình thường.
- Dòng nghĩa **không có** huy hiệu cấp độ, loại từ và ví dụ nghĩa là nó đến từ dịch máy online chứ không phải từ điển — nên kiểm chứng lại khi cần chính xác.

## Tuỳ chỉnh

Mở `langscan.py`, sửa mấy dòng đầu file:

| Biến | Ý nghĩa |
|---|---|
| `HOTKEY_LOOKUP`, `HOTKEY_JA`… | Đổi phím tắt |
| `SHOW_ENGLISH` | `False` = ẩn dòng tiếng Anh |
| `TRANSLATE_VI` | `False` = tắt dịch online (Nhật, Hàn, từ tiếng Anh lạ) |
| `MAX_WORDS` | Số từ tối đa mỗi lần tra |
| `THEME` | `"sang"` (nền trắng ngà, xanh tre, mặc định) hoặc `"toi"` (nền tối) |
| `TONE_COLORS` | Màu theo thanh điệu tiếng Trung |

## Cấu trúc

| File | Việc |
|---|---|
| `langscan.py` | App chính: phím tắt, lấy vùng bôi đen, popup, icon khay |
| `langs.py` | Nhận diện chữ viết, lớp thẻ từ chung cho cả 4 ngôn ngữ |
| `dictionary.py` | Tiếng Trung: CVDICT + CC-CEDICT, pinyin, HSK, tách từ |
| `japanese.py` | Tiếng Nhật: JMdict qua jamdict, janome, romaji, JLPT |
| `korean.py` | Tiếng Hàn: kengdic, phiên âm Latin, Hán tự |
| `english.py` | Tiếng Anh: từ điển Anh–Việt, IPA, CEFR, thuật ngữ IT, đưa về dạng gốc |
| `reverse.py` | Tra ngược Việt → Trung/Anh và tra bằng pinyin, có chỉ mục cache |
| `translate.py` | Dịch cả câu online, cache SQLite, tự chuyển sang dịch offline khi mất mạng |
| `offline_mt.py` | Dịch offline bằng mô hình Argos (CTranslate2) |
| `terms.py` | Thuật ngữ chuyên ngành (`data/terms/*.tsv`) |
| `autostart.py` | Bật/tắt khởi động cùng Windows |
| `setup_data.py` | Kiểm tra từ điển trong `data/` còn đủ không |
| `caidat_tiengnhat.py` | Cài từ điển tiếng Nhật (đi vòng qua lỗi pip trên Windows) |
| `ocr.py` | Đọc chữ từ ảnh: RapidOCR, OCR của Windows, Tesseract (tiếng Việt) |
| `chandoan.py` | Kiểm tra thiếu gì, hỏng gì |
| `build.py`, `installer.iss` | Đóng gói `.exe` và file cài đặt |
| `paths.py`, `version.py`, `logo.py` | Đường dẫn, số phiên bản, vẽ logo |

Mỗi module chạy độc lập được để kiểm tra nhanh, không cần giao diện:

```
python dictionary.py 我在银行工作
python japanese.py   私は毎日日本語を勉強しています
python korean.py     저는 은행에서 일해요
python english.py    "I am deploying a firewall on the server"
python translate.py  食べる ja
python reverse.py    "ngân hàng"
python reverse.py    yinhang
```

Kiểm tra tự động (cần `pip install pytest`, chạy offline, khoảng 3 giây):

```
python -m pytest tests
```

---

## Nguồn dữ liệu & giấy phép

- **CVDICT** — Từ điển Hán Việt của Phong Phan, CC BY-SA 4.0 — https://github.com/ph0ngp/CVDICT
- **CC-CEDICT** — từ điển Trung–Anh, CC BY-SA 4.0 — https://www.mdbg.net/chinese/dictionary?page=cc-cedict
- **HSK 2.0** — https://github.com/glxxyz/hskhsk.com
- **JMdict / KanjiDic2** — EDRDG, CC BY-SA 4.0, qua gói `jamdict-data`
- **kengdic** — Joe Speigle, MPL 2.0 / LGPL — https://github.com/garfieldnate/kengdic
- **JLPT vocab** — https://github.com/jamsinclair/open-anki-jlpt-decks
- **Từ điển Anh–Việt** — minhqnd/dictionary, CC BY-SA 4.0 — https://github.com/minhqnd/dictionary
- **IPA** — open-dict-data/ipa-dict — https://github.com/open-dict-data/ipa-dict
- **CEFR** — CEFR-J + Octanove, https://github.com/openlanguageprofiles/olp-en-cefrj

## Có thể bổ sung sau (chưa làm)

- Lưu từ vào sổ tay + xuất CSV import Anki
- Câu ví dụ cho tiếng Trung, Nhật, Hàn (tiếng Anh đã có)
- Tách từ cho câu tiếng Việt (dán câu Việt hiện mới dịch cả câu, chưa tra từng từ)
- Tra ngược cho tiếng Nhật và Hàn (hai bộ này nghĩa tiếng Anh nên chưa tìm ngược bằng tiếng Việt được)
- Cấp độ TOPIK cho tiếng Hàn (chưa tìm được danh sách mở đủ tốt)
