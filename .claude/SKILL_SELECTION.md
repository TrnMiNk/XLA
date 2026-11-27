# Bộ skill cho Claude Code — Vietnamese License Plate Recognition

## Cách chọn tự động

Claude Code có khả năng chọn skill dựa trên tên/mô tả. Không có bảo đảm mọi lời nhắc đều kích hoạt đúng skill và **không thể bảo đảm giảm số token**; đo usage thực tế khi cần. Chỉ mô tả được nạp để chọn; nội dung thường nạp khi gọi. Quy tắc định tuyến nằm ở `CLAUDE.md`.

| Tác vụ | Skill tự chọn | Nguồn |
|---|---|---|
| Coding nhỏ, code gọn | `ponytail` | Ponytail |
| Sửa lỗi nhỏ | `surgical-patch` | Caveman |
| Bug phức tạp / khó tái hiện | `systematic-debugging` | Superpowers |
| Cải thiện giao diện Streamlit | `impeccable` | Impeccable (bản gọn) |
| Review diff | `ponytail-review` | Ponytail |
| Triển khai P0/P1 dự án | `implement-mvp` | Bộ project |
| Kiểm thử & nghiệm thu | `verify-mvp`, `verification-before-completion` | Project, Superpowers |
| Soạn nội dung báo cáo | `write-report` | Bộ project |

## Các skill có sẵn nhưng **chỉ gọi thủ công**

`/graphify`, `/caveman`, `/ponytail-audit`, `/lean-build`, `/investigate-first`, `/verify-and-stop`, `/test-driven-development`, `/brainstorming`, `/writing-plans`.

`/graphify` **không thể tạo graph nếu chưa cài Graphify CLI**; bộ ZIP chỉ gồm skill hướng dẫn, không phải công cụ Graphify. Không cài package, chạy script hay tải binary tự động.

## Tại sao không copy toàn bộ 5 repo?

Vì có hàng nghìn file không phải Claude skill (tests, script, bản cho nền tảng khác) và nhiều lệnh/hook không phù hợp hạn nộp một ngày. Các skill chính được giữ nguyên nội dung từ tệp người dùng gửi (chỉ rút ngắn `description` và thay đổi chế độ kích hoạt). `impeccable` và `graphify` dùng bản tích hợp gọn an toàn; tài liệu tham khảo gốc được lưu khi cần. Giấy phép nằm ở `.claude/licenses/`.

## Kiểm tra trong Claude Code

- Mở đúng thư mục project có `CLAUDE.md` và `.claude/skills`.
- Tạo chat mới nếu skill chưa được làm mới trong phiên hiện tại.
- Trong Claude Code, thử `/ponytail`, `/impeccable` hoặc `/verify-mvp`; gõ `/` để xem danh sách lệnh.
- Ví dụ prompt: `Triển khai P0 theo CLAUDE.md. Tự chọn tối đa 2 skill thật sự phù hợp; không cài hook hay dịch vụ ngoài.`
- Nếu muốn báo cáo skill được chọn: `Hãy ghi tên skill đã thực sự kích hoạt ở cuối câu trả lời.`

## Phạm vi kiểm chứng

Các SKILL.md đã được kiểm tra cấu trúc frontmatter YAML ở phía tạo gói và ZIP đã được kiểm tra toàn vẹn. Chưa xác nhận Claude Code trên máy Windows của người dùng tự gọi skill nào, chưa chạy mã nguồn hoặc các script bên ngoài.
