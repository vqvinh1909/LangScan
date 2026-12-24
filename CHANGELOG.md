# Nhật ký thay đổi

## 2.3.0 — 2026-12-24

- **Sửa bản dịch bị dính dòng**: đoạn nhiều dòng dịch ra giữ đúng số dòng, kể cả dòng trống. Đoạn dài có nhiều dòng ngắn được gom lại, gọi mạng ít lần hơn. Bản dịch dính dòng đã lưu trước đây được dịch lại.
- **Dịch rồi dán đè (`Ctrl+Alt+B`)**: đổi chữ đang bôi đen thành bản dịch ngay tại chỗ, giữ xuống dòng và trả lại clipboard cũ. Tiếng Việt dịch sang thứ tiếng chọn trong menu khay (mặc định Anh), thứ tiếng khác dịch sang tiếng Việt.
- **Popup gọn khi dịch câu**: chỉ hiện bản dịch, thẻ từng từ nằm sau nút "Xem từng từ". Câu Nhật / Hàn nhờ vậy không còn gọi mạng cho từng từ. Tra một từ hoặc một thuật ngữ thì vẫn hiện thẻ ngay.
- **Sửa chữ có dấu bị nhận nhầm là tiếng Việt**: "Pokémon", "I met her at a café" giờ tra như tiếng Anh, pinyin có dấu ("yín háng", "wǒ shì xuéshēng") tra như pinyin.
- **Khởi động cùng Windows chạy cả khi dùng pin** và không còn bị Windows tắt sau 3 ngày. Máy đã bật trước đây: tắt rồi bật lại trong menu icon khay để áp dụng.
- Sửa romaji của từ mượn (ファイル → fairu, ヴァイオリン → vaiorin) và phiên âm Hàn (좋아요 → joayo, 좋다 → jota, 연락 → yeollak, 같이 → gachi).
- Dịch câu: đoạn dài không còn bỏ qua Bing; tra nhiều từ cùng lúc chỉ tải trang Bing một lần; câu có hơn 10 thuật ngữ không còn bị chèn nhầm nghĩa; tên kiểu "System.IO" không bị chèn dấu cách.
- Từ lẻ không có trong từ điển chỉ dịch máy, không gọi thêm AI. README nói rõ từ nào được gửi ra ngoài.
- Cài từ điển tiếng Nhật bị ngắt giữa chừng thì chạy lại được. Bộ dịch offline kiểm tra đủ thư viện trước khi tải; `requirements.txt` có thêm `ctranslate2`, `sentencepiece`.
- Sửa `it_terms.tsv` thì chỉ mục tra ngược tự dựng lại.
- Sửa tra tiếng Trung bỏ mất chữ: "琵琶曲" chỉ ra thẻ 琵琶, mất chữ 曲 và không có dòng dịch. Phần còn lại của từ không có trong từ điển giờ được tra tiếp thành thẻ riêng.
- **Thêm 94 thuật ngữ lập trình cơ bản** (Anh · Trung): operator → toán tử, operand, value, type, variable, function, parameter/argument, expression, statement, loop, array, closure, scope... Thẻ từ đơn "Operators" giờ hiện "[IT] toán tử" lên đầu thay vì chỉ "người thợ máy". Bỏ qua các từ đời thường hơn nghĩa lập trình (list, tree, character, library...).
- Sửa bản dịch AI có dấu mở ngoặc lạc ("dây chuyền tự động (build ảnh container"): bảng thuật ngữ gửi kèm cho AI cắt nghĩa "pipeline" giữa chừng ngoặc.
- **Thêm 515 từ viết tắt tiếng Anh** (ngành mới **Viết tắt**): văn phòng (ASAP, FYI, EOD, NDA), chat (BTW, IMO, LOL), kinh doanh (KPI, ROI, B2B), công nghệ (PDF, USB, UI/UX, OTP), tổ chức, đơn vị đo, thứ/tháng... Viết tắt chữ HOA chỉ khớp khi chữ gốc cũng viết HOA, nên "it", "us", "id" trong câu thường không bị nhầm. ETA giờ có thêm nghĩa "giờ đến dự kiến".
- Sửa OCR đọc ngược chữ ngắn: "How to Own an Identity" ra "MOH to Own…", "NOW" ra "MON". Bước tự xoay chữ 180 độ của RapidOCR đoán nhầm nên đã tắt.
- Bỏ OpenRouter khỏi dịch bằng AI: mô hình miễn phí của nó hay báo quá tải (lỗi 429). Còn Gemini, lỗi hay hết lượt thì sang Groq.

## 2.2.0 — 2026-11-11

- **Dịch cả câu chuyển sang Bing** (không cần khóa), Google và MyMemory làm dự phòng. Bing hiểu ngữ cảnh tốt hơn: "Every Muscle Insertion Explained" ra "Giải thích về mọi điểm bám cơ" thay vì "Mỗi lần chèn cơ được giải thích". Bản dịch Google đã lưu trước đây không còn được dùng lại.
- **Dịch bằng AI (tuỳ chọn).** Chuột phải icon khay → Dịch câu bằng AI → nhập khóa Gemini, Groq hoặc OpenRouter (đều có gói miễn phí): dòng dịch hiện bản dịch máy trước rồi thay bằng bản AI, hiểu ngữ cảnh hơn. Thử lần lượt Gemini → Groq → OpenRouter, hết lượt thì sang cái sau. Không có khóa thì app chạy như cũ.
- **Thêm 267 thuật ngữ Anh · Trung → Việt** (tổng 1.214): IT 115 (mạng, quản trị hệ thống, DevOps, helpdesk), Y khoa 66 (giải phẫu, sinh lý), và 2 ngành mới: **Camera** 40 (camera giám sát, nhiếp ảnh) và **Truyện tranh** 46 (manga/manhua/webtoon, cảnh giới tu tiên: 筑基 Trúc Cơ, 金丹 Kim Đan...).
- Thêm thuật ngữ thể thao: muscle insertion, muscle origin, tendon insertion ("Every Muscle Insertion Explained" không còn dịch thành "chèn cơ").
- **Thêm 285 thuật ngữ Anh · Trung → Việt** (947 mục): IT – mạng 97 (jitter, packet loss, routing table, keep-alive...), Y khoa 53, Thể thao 37 (tên các nhóm cơ, bài tập), Kinh tế 27, Logistics 13, Kỹ thuật 15, Xây dựng 10, Môi trường 9, Pháp luật 8, Marketing 8, Giáo dục 8.
- Sửa: bôi đen câu tiếng Anh có chữ "a" hiện nhầm thẻ Marketing "thử nghiệm A/B" (thuật ngữ `A/B testing` bị tách ở dấu `/`).
- Thẻ thuật ngữ viết hoa (Keep-Alive) hiện nhãn ngành thay cho "tên riêng".

## 2.1.1 — 2026-11-01

### Sửa lỗi
- **Dịch cả câu giữ nguyên số, dấu câu, chữ Latin và độ dài.** Trước đây `我有3个苹果` bị dịch mất số 3, và đoạn dài chỉ được dịch phần đầu (120 chữ Hán, 240 ký tự tiếng Anh).
- **Giữ nguyên clipboard**, kể cả ảnh và file; không bôi đen gì thì clipboard không bị đụng tới. App copy chậm không còn ra kết quả rỗng.
- Chặn popup "ma" khi bấm Alt+Tab do thư viện phím bị kẹt trạng thái.
- Bấm nghe lúc mất mạng không còn làm câu đó hỏng âm thanh luôn.
- Một lỗi xử lý không còn làm mọi phím tắt ngừng chạy; chuỗi Latin rất dài không còn gây lỗi đó.
- Lỗi khi chụp màn hình giờ có hiện thông báo.
- Popup và lớp chụp hiện đúng màn hình chứa con trỏ; chụp đúng vùng khi hai màn hình khác tỉ lệ.

### Bảo mật và riêng tư
- **Khởi động cùng Windows giờ chạy quyền thường**, không còn quyền cao nhất. Phím tắt không ăn trong app chạy quyền admin. Máy đã bật trước đây: tắt rồi bật lại trong menu icon khay để áp dụng.
- Log không còn ghi nội dung chữ OCR. README nói rõ chữ nào được gửi ra dịch vụ ngoài.

### Dọn dẹp
- Bỏ nguồn dịch Lingva; `setup_data.py` chỉ còn kiểm tra từ điển vì dữ liệu đã nằm sẵn trong mã nguồn.

## 2.1.0 — 2026-10-22

### Thuật ngữ chuyên ngành: 257 → 659 mục, 4 → 11 ngành
- **7 ngành mới** (Anh · Trung → Việt): Thể thao – dinh dưỡng – phục hồi, Pháp luật, Xây dựng, Marketing, Logistics – vận tải – xuất nhập khẩu, Giáo dục, Môi trường – năng lượng.
- **Mở rộng 4 ngành cũ**: Y khoa thêm giấc ngủ – nhịp sinh học (circadian rhythm, melatonin, suprachiasmatic nucleus, giấc ngủ REM…) và bệnh lý, chẩn đoán; IT thêm bảo mật, AI; Kinh tế thêm doanh nghiệp, lao động, vĩ mô; Kỹ thuật thêm quản lý sản xuất, điện, an toàn.
- *Vẫn là bản do máy soạn — nên nhờ người trong ngành rà lại.*

### Dịch chính xác hơn
- Ép thuật ngữ thông minh hơn: bản dịch đã gần đúng thì giữ nguyên câu tự nhiên, chỉ sửa thuật ngữ dịch sai hẳn ("Nhân siêu âm" → "Nhân trên giao thoa thị giác"). Từ đơn nhiều nghĩa — kể cả chữ Hán 1–2 chữ như 作业, 模板 — chỉ bị ép khi câu có thuật ngữ cùng ngành.
- Viết hoa lại đầu câu sau khi thay thuật ngữ.

### Sửa lỗi
- Không còn mục "Câu pinyin" rác với từ tiếng Anh ("circadian" → 刺儿 搽 点, "melatonin" → 么 拉 T 哦 您) hay chữ IN HOA.
- Phiên âm thuật ngữ tiếng Anh không còn bị cụt.

## 2.0.0 — 2026-10-21

Bản đầu tiên có file cài đặt — người dùng không cần cài Python.

### Cài đặt và giao diện
- **File cài đặt `LangScan-Setup-2.0.0.exe`**: bấm Next là xong, không cần Python, không cần quyền admin. Đã gói sẵn từ điển cả 4 thứ tiếng (kể cả tiếng Nhật) và bộ đọc chữ tiếng Việt. Gỡ cài đặt sạch, không đụng vào chế độ khởi động cùng Windows của bản chạy bằng Python.
- **Logo mới**: chữ ký "Vinh" trên nền tre xanh (cỡ nhỏ là chữ V).
- **Popup mới**: giao diện sáng màu xanh tre, bo góc, nút ✕ ở góc; **kéo để di chuyển**, kéo góc ◢ để **chỉnh to nhỏ** (nhớ cho lần sau). Popup tự co theo nội dung, chiều cao đã kéo là mức tối đa. Đổi lại giao diện tối: `THEME = "toi"`.
- Toàn bộ chữ trên giao diện có dấu tiếng Việt; bỏ phần hiện thừa (từ tiếng Anh phổ biến không kèm "đọc như pinyin" nữa).
- Menu khay hiện số phiên bản.

### Tra từ
- **Tiếng Hàn**: tra được động từ, tính từ bất quy tắc (갔습니다 → 가다, 예뻐요 → 예쁘다, 추워요 → 춥다, 불렀어요 → 부르다…).
- **Gõ phiên âm thay chữ gốc**: pinyin (`wo shi xuesheng` → 我 · 是 · 学生, tách câu pinyin), romaji (`tabemashita` → 食べる, `tokyo` → 東京), phiên âm Latin tiếng Hàn (`annyeonghaseyo` → 안녕하세요).
- **Chữ phồn thể** tách từ đúng (臺灣, 為什麼).
- **Tiếng Anh**: phiên âm IPA đúng dạng chia (went /wɛnt/ chứ không phải /ɡoʊ/ của go).
- **Thuật ngữ chuyên ngành** 4 thứ tiếng (~257 mục, `data/terms/`): IT, Kinh tế – tài chính, Y khoa, Kỹ thuật – sản xuất. Thẻ có nhãn ngành, kèm từ tương đương ở các thứ tiếng kia; tra ngược từ tiếng Việt. *Bản khởi đầu do máy soạn — nên nhờ người trong ngành rà lại.*
- Tiếng Việt **gõ không dấu** (`toi di hoc`, `ngan hang`) được nhận là tiếng Việt.

### Dịch cả câu
- **Phiên âm Latin** dưới câu tiếng Trung / Nhật / Hàn (pinyin, romaji, phiên âm Hàn); nút **▶ Câu gốc** và **▶ Câu dịch** để nghe.
- **Làm sạch câu trước khi dịch**: nối chữ gạch nối và dòng bị ngắt, sửa dấu câu, hạ chữ IN HOA ("COMPASS AI DOANH NGHIỆP" → "La bàn AI doanh nghiệp…").
- **Ép đúng thuật ngữ** khi dịch máy dịch sai ("offline" → "không kết nối mạng" thay vì "ngoại tuyến"); từ nhiều nghĩa chỉ ép khi câu có ngữ cảnh chuyên ngành.
- Đoạn dài được chia theo câu để dịch.
- **Dịch offline khi mất mạng** (Argos Translate, Anh / Trung / Nhật / Hàn → Việt): tải qua menu khay → *Tải bộ dịch offline* (~380MB). Kém Google, chỉ để nắm ý.
- Câu tiếng Việt được đọc bằng giọng Việt (trước bị đọc giọng Trung); âm thanh đã nghe được lưu lại đúng cách.

### Chụp màn hình (OCR)
- **Đọc chữ tiếng Việt có dấu** (Tesseract): "Dasta:" → "Đã sửa:". Bỏ chữ rác ở vùng bị cắt ngang; tách chữ dính ("từcó" → "từ có"); sửa chữ kiểu code bị đọc nhầm ("Ctr1+A1t+Q" → "Ctrl+Alt+Q").
- **`Ctrl+Alt+Z`: chụp lại đúng vùng vừa khoanh** — đọc phụ đề video, game, tài liệu cuộn.
- Nối dòng bị ngắt giữa câu (tiêu đề in hoa không còn mỗi từ một dòng).
- Sửa: OCR Trung / Anh hỏng do xung đột DLL giữa `winrt` và `onnxruntime`; chữ Nhật bị đọc thành tiếng Trung; đo tỉ lệ màn hình 125% sai khi chụp.

### Sửa lỗi khác
- Ô nhập thiếu mất dòng cuối (bôi đen 2 dòng chỉ hiện 1).
- Tra tiếng Nhật từ luồng nền luôn ra rỗng (cả tra ngược Việt → Nhật).
- `setup.bat` cài tiếng Nhật qua đường bị lỗi `WinError 32`.

### Cho người phát triển
- Có git và 246 test tự động (`python -m pytest tests`).
- Đóng gói: `python build.py` (PyInstaller + Inno Setup); số phiên bản ở `version.py`.
- `LangScan.exe --selftest` tự kiểm tra 4 thứ tiếng, OCR, dịch offline → `data/selftest.txt`.

## 1.0.0 — 2026-10-19

Bản đầu tiên: bôi đen / chụp màn hình để tra từ Trung · Nhật · Hàn · Anh, nghĩa tiếng Việt, phiên âm, cấp độ HSK / JLPT / CEFR, tra ngược Việt → ngoại ngữ, dịch cả câu qua mạng, từ điển thuật ngữ IT tiếng Anh. Chạy bằng Python.
