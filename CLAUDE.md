# CLAUDE.md — Vietnamese License Plate Recognition (PTIT)

Guidance for Claude Code when working in this repository.

## Mục tiêu và hạn chót

- Dự án bài tập lớn môn **Xử lý ảnh — PTIT**: "Xây dựng hệ thống nhận diện biển số xe Việt Nam từ hình ảnh sử dụng OpenCV và OCR".
- **Hạn nộp: 19/11/2026**. Ưu tiên sản phẩm MVP có thể chạy, kết quả kiểm thử thật và báo cáo có số liệu; không mở rộng ngoài phạm vi khi chưa cần.
- Giao tiếp với người dùng bằng **tiếng Việt**, ngắn gọn, nói rõ kết quả kiểm chứng và giới hạn. Tên hàm/biến bằng tiếng Anh, tài liệu và chú thích nhất quán.
- Trước khi sửa: kiểm tra cấu trúc và file hiện có. Không mặc định rằng code, trọng số YOLO, dataset hay báo cáo đã tồn tại. Không tạo lại thứ đã có.

## Phạm vi MVP (bắt buộc)

1. Nhập ảnh JPG/PNG/JPEG từ giao diện Streamlit.
2. **Tự động phát hiện vùng biển số** bằng checkpoint phát hiện biển số có nguồn gốc rõ ràng, nếu khả dụng. Không dùng YOLO pretrained COCO và mặc định rằng nó có lớp "license plate".
3. Cắt vùng biển số, tiền xử lý **OpenCV** và nhận dạng chuỗi ký tự bằng **EasyOCR**.
4. Hiển thị ít nhất: ảnh gốc với bounding box, ảnh biển số đã cắt, ảnh sau tiền xử lý, chuỗi OCR; trạng thái thất bại phải rõ ràng.
5. So sánh OCR trên crop gốc và crop đã tiền xử lý trên **cùng bộ ảnh**, lưu CSV đánh giá (đúng toàn chuỗi, CER nếu có ground truth).
6. Có hướng dẫn chạy, danh sách thư viện, ví dụ ảnh và báo cáo mô tả phương pháp, kết quả thật, hạn chế.

Nếu không lấy được checkpoint tương thích hoặc phát hiện thất bại: báo rõ; dùng **phát hiện bằng contour hoặc chọn ROI thủ công** làm phương án dự phòng, gắn nhãn chế độ thủ công. Không biến ROI thủ công thành tuyên bố "tự động".

## Ngoài phạm vi đến khi MVP hoàn thành

- Huấn luyện YOLO từ đầu; webcam/video real-time; hỗ trợ bãi đỗ xe/đăng nhập/REST API; MySQL; nhận diện nhiều xe mỗi frame; deployment cloud.
- Không tự tạo số liệu độ chính xác, dataset, checkpoint, ảnh minh họa "kết quả thực tế" hay tài liệu tham khảo.

## Công nghệ và kiến trúc dự kiến

- **Python 3.10–3.12**, OpenCV, NumPy, EasyOCR, Streamlit, pandas; có thể dùng Ultralytics nếu checkpoint license-plate chuyên biệt tương thích và hợp lệ.
- Cấu trúc mục tiêu (chỉ tạo khi bắt đầu triển khai):
  - `backend/`: logic xử lý ảnh (package Python, import dạng `from backend import pipeline`):
    - `backend/detection.py`: tìm box biển số, chuẩn hóa tọa độ.
    - `backend/preprocessing.py`: gray/denoise/CLAHE/threshold, bảo toàn ảnh gốc.
    - `backend/recognition.py`: OCR + chuẩn hóa chuỗi, không bịa ký tự.
    - `backend/pipeline.py`: kết nối các bước và trả kết quả rõ ràng.
    - `backend/evaluation.py`: tính metric từ nhãn thật (chưa tạo).
    - `backend/tests/`: unit tests.
  - `frontend/app.py`: Streamlit UI, gọi thẳng module `backend`, không chứa thuật toán nặng. Không REST API/React/Node/service riêng.
  - Thư mục gốc: `samples/` ảnh mẫu có quyền sử dụng; `outputs/` CSV/ảnh thí nghiệm; `docs/` kiến trúc và báo cáo; `CLAUDE.md`, `.claude/`, `README.md`.
- Tránh abstraction thừa, microservice, database và việc cài quá nhiều thư viện.

## Bất biến xử lý ảnh

- OpenCV dùng BGR, Streamlit/PIL hiển thị RGB: chuyển đổi rõ ràng, kiểm tra ảnh `None`/rỗng.
- Giữ nguyên bản gốc; lưu riêng ảnh crop, gray, enhanced, binary để quan sát trung gian.
- Xử lý ảnh nghiêng, kém sáng, kích thước nhỏ ở mức best-effort; thông báo không phát hiện được thay vì crash.
- Tách detection và OCR, không coi độ tin cậy của detector là độ chính xác OCR.
- Mọi phép đo phải dựa trên ground truth; OCR trả chuỗi rỗng là thất bại hợp lệ, không thay bằng chuỗi giả.
- Nếu dùng checkpoint/dataset tải ngoài: ghi URL nguồn, phiên bản, giấy phép và cách tái lập. Không commit model trọng số lớn hoặc dataset nhạy cảm.
- Chỉ xử lý ảnh có quyền sử dụng; che thông tin định danh nhạy cảm khi công bố báo cáo nếu cần.

## Cách làm việc để tiết kiệm thời gian và usage

- Đọc `.claude/plans/MVP.md` rồi thực hiện theo lát cắt nhỏ có thể chạy. Mỗi lần sửa một mục tiêu, tối thiểu hóa số file đụng tới.
- Không hỏi lại các yêu cầu đã rõ. Khi thiếu checkpoint, thử lựa chọn khả thi và báo rủi ro; không mắc kẹt ở bước tải model.
- Ưu tiên hoàn thiện pipeline với 1 ảnh thực và test tối thiểu trước khi làm giao diện đẹp.
- Trước khi tuyên bố "xong": chạy lệnh kiểm thử liên quan và demo thực nếu có môi trường/ảnh; nếu không chạy được phải ghi rõ lý do.
- Không xóa dữ liệu hay `git reset --hard`; không `git push`, tải binary từ nguồn không đáng tin, hoặc thay đổi thiết lập hệ thống nếu chưa có yêu cầu rõ.
- Khi hoàn tất mỗi mốc: báo **file đã sửa / lệnh đã chạy / kết quả thật / vấn đề còn lại / bước tiếp theo**.

## Lệnh PowerShell dự kiến (sau khi đã tạo mã nguồn)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run frontend/app.py
python -m pytest backend/tests -q
```

Nếu PowerShell chặn `Activate.ps1`, dùng trực tiếp `.\.venv\Scripts\python.exe` thay vì tự ý sửa ExecutionPolicy toàn máy.

## Skills và tài liệu nhiệm vụ

- `/.claude/plans/MVP.md`: thứ tự triển khai và điều kiện nghiệm thu.
- `/implement-mvp`: triển khai từng giai đoạn MVP.
- `/verify-mvp`: kiểm chứng, đo số liệu và lập checklist nộp.
- `/write-report`: chuẩn bị nội dung báo cáo dựa trên code và kết quả thực nghiệm.
- Chi tiết đánh giá trong `.claude/references/EVALUATION.md`.

## Định tuyến skill tự động (tiết kiệm token)

- Ở **mỗi nhiệm vụ mới**, dựa vào mục tiêu để tự chọn **0–2 skill phù hợp nhất** từ mô tả của `.claude/skills/*/SKILL.md`; không đọc tất cả SKILL.md trước. Kích hoạt khi thật sự hữu ích; không cần skill cho việc đơn giản.
- **Code tính năng nhỏ:** `ponytail` (ưu tiên thay đổi tối thiểu). **Sửa bug nhỏ:** `surgical-patch`; **bug khó, chưa rõ nguyên nhân:** `systematic-debugging`. **Thiết kế giao diện Streamlit:** `impeccable`. **Review code:** `ponytail-review`.
- **Triển khai các mốc bài tập lớn:** `implement-mvp`; **kiểm thử/chuẩn bị nộp:** `verify-mvp`; **viết báo cáo:** `write-report`. Trước khi báo hoàn tất cần có bằng chứng kiểm chứng; dùng `verification-before-completion` nếu phù hợp.
- Không tự động chạy `graphify`, `caveman`, `brainstorming`, `writing-plans`, `ponytail-audit`, `test-driven-development` hay các skill ghi `disable-model-invocation: true`: chỉ khi người dùng gọi trực tiếp.
- Skill là **hướng dẫn theo nhiệm vụ**, không phải bộ lệnh chạy tất cả lúc khởi động. Không tự cài plugin, CLI, hook, MCP, mô hình hoặc gửi dữ liệu ra dịch vụ ngoài; hỏi trước nếu buộc phải làm việc đó.
- Không chạy nhiều subagent song song chỉ vì có skill; với dự án nhỏ và hạn 19/11/2026, dùng một agent chính và kiểm thử đúng phạm vi. Nếu các skill xung đột: yêu cầu người dùng và `CLAUDE.md` dự án được ưu tiên; không chạy quy trình dài khi không cần.
- Để tiết kiệm: đọc đúng file cần sửa, sử dụng tìm kiếm cụ thể, giới hạn log dài, tái sử dụng code hiện có; phản hồi ngắn gọn kèm đường dẫn, lệnh test, kết quả thật và việc còn thiếu. Không đánh đổi tính đúng đắn lấy số token.
- Khi được hỏi skill nào đã dùng, chỉ ghi những skill thực sự đã kích hoạt; đừng khẳng định đã dùng skill nếu chưa đọc nội dung.
- Xem `.claude/SKILL_SELECTION.md` để biết danh mục và cách gọi thủ công.
