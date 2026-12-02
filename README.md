# ⚖️ PLĐC Study Hub (LAW1001)

Ứng dụng web ôn tập lý thuyết, trắc nghiệm theo chương và thi thử môn Pháp Luật Đại Cương (LAW1001) xây dựng bằng Streamlit.

## Nội dung tích hợp
- **7 Chương kiến thức trọng tâm** tổng hợp đầy đủ từ tài liệu học phần và Hiến pháp 2013.
- **420 câu hỏi trắc nghiệm theo chương** (60 câu/chương) có lọc mức Vừa/Khó, chấm điểm tức thì và hiển thị giải thích chi tiết lý do ngay khi chọn.
- **03 Đề thi thử cố định (NGH 1, NGH 2, NGH 3)**: 60 câu / 60 phút / đề, đồng hồ đếm ngược, chấm điểm thang 10 và lọc câu sai kèm giải thích chi tiết.

## Chạy trên VS Code
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Đẩy lên GitHub (`PLDC_NGHUY`)
```bash
git init
git add .
git commit -m "Rebuild PLDC LAW1001 app with 7 chapters and 3 mock exams"
git branch -M main
git remote add origin https://github.com/huynguyen1412j-droid/PLDC_NGHUY.git
git push -u origin main --force
```
