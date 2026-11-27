# Cách sử dụng bộ cấu hình Claude Code

Bộ này **chỉ gồm hướng dẫn cho Claude Code**, chưa có code nhận diện biển số.

1. Tạo một thư mục dự án Windows mới, ví dụ `C:\Users\trann\Desktop\Vietnamese-License-Plate-Recognition`.
2. Giải nén toàn bộ zip vào **gốc thư mục dự án**. Phải nhìn thấy `CLAUDE.md` và `.claude/` cạnh nhau, không bị lồng thêm 1 tầng.
3. Mở đúng thư mục bằng VS Code, mở Claude Code ở thư mục đó.
4. Dán prompt:

> Đọc CLAUDE.md và .claude/plans/MVP.md. Triển khai MVP P0 trước: kiểm tra môi trường, tạo cấu trúc Python tối thiểu, chọn phương án phát hiện biển số có nguồn rõ, xây dựng pipeline xử lý ảnh + OCR chạy trên một ảnh thực. Không làm webcam, tài khoản, MySQL hoặc tính năng ngoài phạm vi. Sau mỗi bước báo file sửa, lệnh test và kết quả thực. Nếu không có checkpoint, dùng fallback được gắn nhãn rõ, không bịa kết quả.

5. Khi P0 xong, gọi `/implement-mvp` để tiếp tục P1. Sau đó gọi `/verify-mvp` và `/write-report`.
6. Các file `.claude/settings.json`, `rules/*.md`, `skills/*/SKILL.md` theo định dạng Claude Code; không cần cài plugin riêng.

Lưu ý: thư mục `.claude` có dấu chấm đứng đầu, Windows File Explorer có thể hiện thư mục ẩn tùy cấu hình.


## Bản tích hợp skill tự chọn (2026-11-18)

- Giải nén ZIP **vào gốc project** đang mở VS Code, chọn Merge/Replace đối với `CLAUDE.md` và 3 skill MVP cũ. Nếu đã tự sửa `CLAUDE.md` hoặc các file `.claude` cũ, hãy sao lưu/so sánh trước khi ghi đè.
- Khởi động phiên Claude Code mới, gõ `/` để xem các skill đã nhận, hoặc thử `/ponytail`.
- Claude sẽ tự chọn skill phù hợp khi mô tả tác vụ khớp, không cần gọi slash command cho mọi tác vụ. Không có hook kích hoạt ngầm.
- Không cần cài các repo/plugin bên ngoài để dùng các skill thuần Markdown. Graphify CLI riêng nếu muốn tạo graph thực, Impeccable bản tích hợp không chạy launcher/script tải binary.
- Xem `.claude/SKILL_SELECTION.md` để biết quy tắc chọn.
