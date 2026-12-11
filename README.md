# GitLab & GitHub — CS420C
Demo máy tính Python và quy trình quản lý mã nguồn phân tán. Yêu cầu Git >= 2.28, Python 3.10+; CI dùng Python 3.12.

## Chạy cục bộ (Windows PowerShell hoặc terminal)
```sh
python calculator.py
python -m unittest discover -s tests -v
python lab_local.py
```
`lab_local.py` tạo các kho bare trong thư mục tạm và xóa sau khi kết thúc. Không đụng tới kho thật, không cần mạng. `test_results.txt` và `git_results.txt` là kết quả chạy thực tế của bản demo; commit hash thay đổi mỗi lần chạy.

## Đưa lên hai nền tảng
Tạo repository trống trên GitHub và project trống trên GitLab (không khởi tạo README). Thay USER bằng namespace thực tế, REPO bằng tên kho; xác thực SSH hoặc HTTPS bằng credential manager/token có quyền phù hợp. Không ghi token vào mã hoặc URL lưu trong Git.
```sh
git init -b main
git config user.name "Your Name"
git config user.email "your-email@example.com"
git add .
git commit -m "Initial project"
git remote add origin https://github.com/USER/REPO.git
git remote add mirror https://gitlab.com/USER/REPO.git
git push -u origin main
git push mirror main
```
Nếu muốn bảo vệ main, cấu hình sau lần push đầu: hạn chế direct push, yêu cầu PR/MR và CI thành công nếu gói dịch vụ hỗ trợ. Đảm bảo Actions/runner được bật, kiểm tra quota. `origin` là kho chính; `mirror` chỉ nhận cập nhật từ người phụ trách.

## Thực hành PR/MR
```sh
git switch main
git pull --ff-only origin main
git switch -c feature/demo
git add calculator.py
git commit -m "Describe actual change"
git push -u origin feature/demo
```
Trước `git add`, thực hiện một thay đổi thật, ví dụ thêm hàm multiply và cập nhật tests (add cả tệp test). Tạo PR trên GitHub, đợi CI, review, merge. Sau khi merge, `git switch main; git pull --ff-only origin main; git push mirror main`. Để thực hành MR riêng trên GitLab, tạo nhánh từ main mới nhất và push tới mirror, tạo MR, chạy CI/review. Nếu GitHub là nguồn chính, không merge MR vào main GitLab độc lập; đóng MR sau khi trình diễn, hoặc thực hành merge trong project GitLab riêng để tránh phân kỳ. Đồng bộ main không đồng bộ PR/MR, issue, cài đặt hay log CI.

## CI thất bại
Tạo nhánh feature/fail-ci từ main, sửa `add` thành `return a - b`, commit và push nhánh lên cả hai remote, mở PR/MR. Test add phải fail; package phải không chạy. Sửa lại, commit và push, kiểm tra test xanh. Không merge bản lỗi. Dùng `git log --oneline --graph --all` và `git ls-remote origin refs/heads/main` / `git ls-remote mirror refs/heads/main` để thu bằng chứng.

## Kết quả thực tế và giới hạn
Đã chạy các test Python và bài lab Git cục bộ. Chưa có lần chạy GitHub Actions/GitLab CI trên tài khoản người dùng. Khi thực hành, chụp màn hình repository, PR/MR, pipeline fail/pass và artifact, ghi ngày, commit SHA, runner, số test. Không đưa token hoặc dữ liệu cá nhân vào ảnh.
GitHub Actions CI/CD demonstration.

Feature branch demonstration for GitLab and GitHub.
