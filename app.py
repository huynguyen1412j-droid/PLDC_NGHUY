import json
import time
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components
from theory_data import THEORY_BY_CHAPTER

# ==================== CẤU HÌNH TRANG ====================
st.set_page_config(
    page_title="Pháp Luật Đại Cương (LAW1001) — Ôn Tập & Thi Thử",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ==================== CSS TỐI GIẢN + NỀN HỌA TIẾT NHẸ ====================
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Be Vietnam Pro', sans-serif !important;
    color: #0F172A;
}

/* Nền sáng tối giản kèm chấm lưới nhẹ tạo chiều sâu */
.stApp {
    background-color: #F1F5F9 !important;
    background-image:
        radial-gradient(at 15% 10%, rgba(219, 234, 254, 0.75) 0px, transparent 48%),
        radial-gradient(at 88% 85%, rgba(226, 232, 240, 0.85) 0px, transparent 52%),
        radial-gradient(#CBD5E1 0.8px, transparent 0.8px) !important;
    background-size: 100% 100%, 100% 100%, 22px 22px !important;
    color: #0F172A !important;
}

header[data-testid="stHeader"] {
    background: transparent !important;
}

.block-container {
    max-width: 1180px !important;
    padding-top: 1.4rem !important;
    padding-bottom: 3rem !important;
}

/* Ép chữ mặc định luôn đậm rõ trên nền sáng */
h1, h2, h3, h4, p, li, label, .stMarkdown {
    color: #0F172A;
}
.stCaption, [data-testid="stCaptionContainer"] p {
    color: #475569 !important;
}

/* Nút bấm tối giản */
div.stButton > button,
div.stFormSubmitButton > button {
    background-color: #FFFFFF !important;
    color: #1E293B !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    padding: 0.5rem 1rem !important;
    box-shadow: 0 1px 3px rgba(15, 23, 42, 0.05) !important;
    transition: all 0.18s ease !important;
}
div.stButton > button:hover,
div.stFormSubmitButton > button:hover {
    background-color: #F8FAFC !important;
    border-color: #1D4ED8 !important;
    color: #1D4ED8 !important;
}

/* Nút Primary: Xanh Navy thanh lịch */
div.stButton > button[kind="primary"],
div.stButton > button[data-testid="stBaseButton-primary"],
div.stFormSubmitButton > button[kind="primary"],
div.stFormSubmitButton > button[data-testid="stBaseButton-primary"] {
    background-color: #1E3A8A !important;
    color: #FFFFFF !important;
    border: 1px solid #1E3A8A !important;
    box-shadow: 0 4px 12px rgba(30, 58, 138, 0.18) !important;
}
div.stButton > button[kind="primary"]:hover,
div.stButton > button[data-testid="stBaseButton-primary"]:hover,
div.stFormSubmitButton > button[kind="primary"]:hover,
div.stFormSubmitButton > button[data-testid="stBaseButton-primary"]:hover {
    background-color: #1D4ED8 !important;
    border-color: #1D4ED8 !important;
    color: #FFFFFF !important;
}

/* Brand & Header */
.brand-name {
    font-size: 20px;
    font-weight: 800;
    color: #0F172A !important;
    padding-top: 6px;
    letter-spacing: -0.3px;
}
.brand-sub {
    font-size: 12px;
    font-weight: 500;
    color: #64748B !important;
    margin-left: 8px;
}

/* Khối Hero tối giản */
.hero-box {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 16px;
    padding: 28px 32px;
    box-shadow: 0 4px 20px rgba(15, 23, 42, 0.04);
    margin-bottom: 24px;
}
.hero-tag {
    display: inline-block;
    background: #EFF6FF;
    color: #1D4ED8;
    font-size: 12px;
    font-weight: 700;
    padding: 4px 12px;
    border-radius: 999px;
    margin-bottom: 10px;
}
.hero-title {
    font-size: 30px;
    font-weight: 800;
    color: #0F172A !important;
    margin: 0 0 8px 0;
    line-height: 1.25;
}
.hero-desc {
    font-size: 15px;
    color: #475569 !important;
    margin: 0;
    line-height: 1.6;
}

/* Thẻ thống kê nhỏ */
.stat-card {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 14px;
    padding: 16px 18px;
    text-align: center;
    box-shadow: 0 2px 10px rgba(15, 23, 42, 0.03);
}
.stat-num {
    font-size: 26px;
    font-weight: 800;
    color: #1E3A8A;
    line-height: 1.2;
}
.stat-label {
    font-size: 13px;
    color: #64748B;
    margin-top: 4px;
}

/* Thẻ chương tối giản (trắng viền trái xanh navy) */
.chapter-item {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-left: 4px solid #1E3A8A;
    border-radius: 14px;
    padding: 16px 18px;
    margin-bottom: 8px;
    min-height: 118px;
    box-shadow: 0 2px 10px rgba(15, 23, 42, 0.03);
}
.chapter-num {
    font-size: 12px;
    font-weight: 700;
    color: #1D4ED8;
    text-transform: uppercase;
    letter-spacing: 0.4px;
}
.chapter-title {
    font-size: 15px;
    font-weight: 700;
    color: #0F172A !important;
    margin: 4px 0 6px 0;
    line-height: 1.35;
}
.chapter-sub {
    font-size: 13px;
    color: #64748B !important;
    margin: 0;
    line-height: 1.45;
}

/* Thẻ đề thi thử */
.exam-card {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-top: 4px solid #1E3A8A;
    border-radius: 14px;
    padding: 20px;
    margin-bottom: 10px;
    box-shadow: 0 3px 12px rgba(15, 23, 42, 0.04);
}
.exam-code {
    display: inline-block;
    background: #F1F5F9;
    color: #1E3A8A;
    font-size: 12px;
    font-weight: 700;
    padding: 3px 10px;
    border-radius: 6px;
    margin-bottom: 8px;
}
.exam-title {
    font-size: 17px;
    font-weight: 800;
    color: #0F172A !important;
    margin: 0 0 6px 0;
}
.exam-desc {
    font-size: 13px;
    color: #475569 !important;
    margin: 0;
}

/* Khung nội dung lý thuyết */
.theory-card {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 16px;
    padding: 24px 28px;
    box-shadow: 0 3px 14px rgba(15, 23, 42, 0.04);
    line-height: 1.7;
}

/* Khung câu hỏi trắc nghiệm */
.q-card {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-left: 4px solid #334155;
    border-radius: 12px;
    padding: 16px 20px;
    margin-top: 14px;
    margin-bottom: 8px;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03);
}
.q-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 6px;
}
.q-num {
    font-weight: 800;
    font-size: 14px;
    color: #1E3A8A;
}
.badge-vua {
    background: #ECFDF5;
    color: #047857;
    font-size: 11px;
    font-weight: 700;
    padding: 2px 10px;
    border-radius: 999px;
}
.badge-kho {
    background: #FEF2F2;
    color: #B91C1C;
    font-size: 11px;
    font-weight: 700;
    padding: 2px 10px;
    border-radius: 999px;
}
.q-text {
    font-size: 15px;
    color: #0F172A !important;
    line-height: 1.55;
}

/* Hộp phản hồi & giải thích đáp án */
.exp-correct {
    background: #F0FDF4;
    border: 1px solid #BBF7D0;
    border-left: 4px solid #16A34A;
    border-radius: 10px;
    padding: 12px 16px;
    margin: 6px 0 14px 0;
    color: #14532D !important;
    font-size: 14px;
    line-height: 1.55;
}
.exp-wrong {
    background: #FEF2F2;
    border: 1px solid #FECACA;
    border-left: 4px solid #DC2626;
    border-radius: 10px;
    padding: 12px 16px;
    margin: 6px 0 14px 0;
    color: #7F1D1D !important;
    font-size: 14px;
    line-height: 1.55;
}

/* Radio & Tabs rõ chữ trên nền sáng */
div[data-testid="stRadio"] label p {
    color: #1E293B !important;
    font-size: 14.5px !important;
    line-height: 1.5 !important;
}
div[data-testid="stTabs"] button p {
    color: #0F172A !important;
    font-weight: 700 !important;
    font-size: 15px !important;
}
</style>
""",
    unsafe_allow_html=True,
)


# ==================== TẢI DỮ LIỆU ====================
@st.cache_data
def load_chapters():
    p = Path("data/chapters_quiz.json")
    return json.loads(p.read_text(encoding="utf-8"))["chapters"] if p.exists() else []


@st.cache_data
def load_exams():
    p = Path("data/mock_exams.json")
    return json.loads(p.read_text(encoding="utf-8"))["exams"] if p.exists() else []


CHAPTERS = load_chapters()
EXAMS = load_exams()

if "page" not in st.session_state:
    st.session_state.page = "home"
if "selected_chapter" not in st.session_state:
    st.session_state.selected_chapter = 1
if "active_exam_code" not in st.session_state:
    st.session_state.active_exam_code = None
if "exam_start_time" not in st.session_state:
    st.session_state.exam_start_time = None
if "exam_submitted" not in st.session_state:
    st.session_state.exam_submitted = False
if "exam_answers" not in st.session_state:
    st.session_state.exam_answers = {}
if "exam_history" not in st.session_state:
    st.session_state.exam_history = []


# ==================== ĐỒNG HỒ ĐẾM NGƯỢC 60 PHÚT ====================
def render_countdown(remaining_seconds: int):
    html_code = f"""
    <div style="background:#0F172A; color:#F8FAFC; padding:11px 18px; border-radius:10px;
                font-family:'Be Vietnam Pro',sans-serif; font-weight:700; font-size:17px;
                text-align:center; border:1px solid #334155;">
        ⏱️ Thời gian còn lại: <span id="timer" style="color:#60A5FA; font-weight:800;">--:--</span>
    </div>
    <script>
        let sec = {max(0, int(remaining_seconds))};
        const el = document.getElementById("timer");
        function tick() {{
            const m = Math.floor(sec / 60);
            const s = sec % 60;
            el.textContent = String(m).padStart(2, '0') + ":" + String(s).padStart(2, '0');
            if (sec <= 300) el.style.color = "#F87171";
            if (sec > 0) {{ sec--; setTimeout(tick, 1000); }}
            else {{ el.textContent = "HẾT GIỜ"; }}
        }}
        tick();
    </script>
    """
    components.html(html_code, height=56)


# ==================== THANH ĐIỀU HƯỚNG ====================
def render_navbar():
    col_brand, col_h, col_p, col_e = st.columns([4.4, 1.4, 1.9, 1.9])
    with col_brand:
        st.markdown(
            '<div class="brand-name">⚖️ PLĐC Study Hub <span class="brand-sub">LAW1001</span></div>',
            unsafe_allow_html=True,
        )
    with col_h:
        if st.button("🏠 Trang chủ", use_container_width=True, type="primary" if st.session_state.page == "home" else "secondary"):
            st.session_state.page = "home"
            st.rerun()
    with col_p:
        if st.button("📚 Ôn tập 7 Chương", use_container_width=True, type="primary" if st.session_state.page == "study" else "secondary"):
            st.session_state.page = "study"
            st.rerun()
    with col_e:
        if st.button("📝 Thi thử (3 Đề)", use_container_width=True, type="primary" if st.session_state.page == "exam" else "secondary"):
            st.session_state.page = "exam"
            st.rerun()
    st.markdown('<hr style="margin:10px 0 22px 0; border:none; border-top:1px solid #CBD5E1;">', unsafe_allow_html=True)


# ==================== TRANG CHỦ ====================
def render_home():
    hero_html = (
        '<div class="hero-box">'
        '<span class="hero-tag">HỌC PHẦN PHÁP LUẬT ĐẠI CƯƠNG • LAW1001</span>'
        '<div class="hero-title">Hệ thống Ôn tập Lý thuyết, Trắc nghiệm & Thi thử</div>'
        '<p class="hero-desc">'
        'Tổng hợp đầy đủ kiến thức trọng tâm 7 chương, 420 câu hỏi trắc nghiệm ôn tập kèm đáp án và giải thích chi tiết ngay khi chọn, '
        'cùng 03 đề thi thử cuối kỳ chuẩn cấu trúc 60 câu / 60 phút.'
        '</p>'
        '</div>'
    )
    st.markdown(hero_html, unsafe_allow_html=True)

    # Thống kê nhanh
    c1, c2, c3, c4 = st.columns(4)
    stats = [
        ("7 Chương", "Lý thuyết trọng tâm"),
        ("420 Câu", "Trắc nghiệm kèm giải thích"),
        ("3 Bộ Đề", "NGH 1 • NGH 2 • NGH 3"),
        ("60 Phút", "Cấu trúc chuẩn cuối kỳ"),
    ]
    for col, (num, lbl) in zip([c1, c2, c3, c4], stats):
        with col:
            st.markdown(
                f'<div class="stat-card"><div class="stat-num">{num}</div><div class="stat-label">{lbl}</div></div>',
                unsafe_allow_html=True,
            )

    st.markdown('<h3 style="margin:28px 0 12px 0; font-weight:800;">1. Ôn tập Kiến thức & Trắc nghiệm theo Chương</h3>', unsafe_allow_html=True)

    # Lưới 7 chương (hàng 3, 3, 1)
    for row_start in range(0, len(CHAPTERS), 3):
        cols = st.columns(3)
        for idx, ch in enumerate(CHAPTERS[row_start:row_start + 3]):
            with cols[idx]:
                clean_title = ch["title"].split(": ", 1)[-1]
                card_html = (
                    '<div class="chapter-item">'
                    f'<div class="chapter-num">Chương {ch["id"]} • {len(ch["questions"])} câu</div>'
                    f'<div class="chapter-title">{clean_title}</div>'
                    f'<p class="chapter-sub">{ch["subtitle"]}</p>'
                    '</div>'
                )
                st.markdown(card_html, unsafe_allow_html=True)
                if st.button(f"Vào ôn Chương {ch['id']} →", key=f"home_ch_{ch['id']}", use_container_width=True):
                    st.session_state.selected_chapter = ch["id"]
                    st.session_state.page = "study"
                    st.rerun()

    st.markdown('<h3 style="margin:28px 0 12px 0; font-weight:800;">2. Phòng Thi Thử Tổng Hợp (60 Câu / 60 Phút)</h3>', unsafe_allow_html=True)
    ecols = st.columns(3)
    for idx, ex in enumerate(EXAMS):
        with ecols[idx]:
            ex_html = (
                '<div class="exam-card">'
                f'<span class="exam-code">MÃ ĐỀ: {ex["code"]}</span>'
                f'<div class="exam-title">Đề thi thử số {idx + 1}</div>'
                f'<p class="exam-desc">{ex["description"]}</p>'
                '</div>'
            )
            st.markdown(ex_html, unsafe_allow_html=True)
            if st.button(f"Bắt đầu làm {ex['code']} →", key=f"home_ex_{ex['code']}", type="primary", use_container_width=True):
                start_exam(ex["code"])
                st.session_state.page = "exam"
                st.rerun()


# ==================== TRANG ÔN TẬP THEO CHƯƠNG ====================
def render_study():
    st.markdown('<h2 style="margin:0 0 10px 0; font-weight:800;">📚 Ôn tập Kiến thức & Trắc nghiệm theo Chương</h2>', unsafe_allow_html=True)

    chap_map = {ch["id"]: f"{ch['title']} ({len(ch['questions'])} câu)" for ch in CHAPTERS}
    selected_id = st.selectbox(
        "Chọn chương muốn ôn tập:",
        options=list(chap_map.keys()),
        index=st.session_state.selected_chapter - 1,
        format_func=lambda cid: chap_map[cid],
    )
    st.session_state.selected_chapter = selected_id
    chapter = next(ch for ch in CHAPTERS if ch["id"] == selected_id)
    questions = chapter["questions"]

    tab_theory, tab_quiz = st.tabs([
        f"📖 Lý thuyết Chương {selected_id}",
        f"📝 Trắc nghiệm Chương {selected_id} ({len(questions)} câu)",
    ])

    with tab_theory:
        st.markdown('<div class="theory-card">', unsafe_allow_html=True)
        st.markdown(THEORY_BY_CHAPTER.get(selected_id, "Đang cập nhật nội dung lý thuyết."))
        st.markdown("</div>", unsafe_allow_html=True)

    with tab_quiz:
        col_f, col_stat, col_rst = st.columns([2, 2.2, 1.2])
        with col_f:
            level_filter = st.radio(
                "Lọc mức độ:",
                ["Tất cả (60 câu)", "Mức Vừa", "Mức Khó"],
                horizontal=True,
                key=f"filter_ch_{selected_id}",
            )

        filtered_qs = questions
        if level_filter == "Mức Vừa":
            filtered_qs = [q for q in questions if q["level"] == "Vừa"]
        elif level_filter == "Mức Khó":
            filtered_qs = [q for q in questions if q["level"] == "Khó"]

        # Tính tiến độ làm bài trong chương hiện tại
        answered = 0
        correct = 0
        for q in filtered_qs:
            val = st.session_state.get(f"quiz_{selected_id}_{q['num']}")
            if val:
                answered += 1
                if val.split(".")[0] == q["answer"]:
                    correct += 1

        with col_stat:
            pct = int((correct / answered) * 100) if answered else 0
            st.info(f"Tiến độ: **{answered}/{len(filtered_qs)}** câu đã làm • Đúng: **{correct}** ({pct}%)")
        with col_rst:
            if st.button("🔄 Làm lại chương này", use_container_width=True):
                for q in questions:
                    k = f"quiz_{selected_id}_{q['num']}"
                    if k in st.session_state:
                        del st.session_state[k]
                st.rerun()

        # Hiển thị câu hỏi + phản hồi đáp án & giải thích tức thì
        for q in filtered_qs:
            q_key = f"quiz_{selected_id}_{q['num']}"
            badge_cls = "badge-kho" if q["level"] == "Khó" else "badge-vua"
            q_html = (
                '<div class="q-card">'
                '<div class="q-header">'
                f'<span class="q-num">Câu {q["num"]}</span>'
                f'<span class="{badge_cls}">Mức {q["level"]}</span>'
                '</div>'
                f'<div class="q-text">{q["question"]}</div>'
                '</div>'
            )
            st.markdown(q_html, unsafe_allow_html=True)

            opts = [f"{k}. {v}" for k, v in q["options"].items()]
            choice = st.radio(
                f"Đáp án câu {q['num']}",
                opts,
                index=None,
                key=q_key,
                label_visibility="collapsed",
            )

            if choice:
                chosen = choice.split(".")[0]
                right = q["answer"]
                exp = q["explanation"]
                if chosen == right:
                    st.markdown(
                        f'<div class="exp-correct"><b>✅ Chính xác! Đáp án đúng là {right}.</b><br>'
                        f'<b>💡 Giải thích:</b> {exp}</div>',
                        unsafe_allow_html=True,
                    )
                else:
                    st.markdown(
                        f'<div class="exp-wrong"><b>❌ Chưa chính xác (bạn chọn {chosen}). Đáp án đúng là {right}.</b><br>'
                        f'<b>💡 Giải thích:</b> {exp}</div>',
                        unsafe_allow_html=True,
                    )


# ==================== PHÒNG THI THỬ (3 BỘ ĐỀ 60 PHÚT) ====================
def start_exam(code: str):
    st.session_state.active_exam_code = code
    st.session_state.exam_start_time = time.time()
    st.session_state.exam_submitted = False
    st.session_state.exam_answers = {}
    # Xóa state radio cũ của đề này
    for i in range(1, 61):
        k = f"ex_{code}_{i}"
        if k in st.session_state:
            del st.session_state[k]


def render_exam():
    st.markdown('<h2 style="margin:0 0 12px 0; font-weight:800;">📝 Phòng Thi Thử Tổng Hợp (3 Bộ Đề • 60 Phút)</h2>', unsafe_allow_html=True)

    # Nếu chưa chọn đề -> hiện danh sách 3 bộ đề
    if not st.session_state.active_exam_code:
        st.caption("Chọn 01 trong 03 bộ đề dưới đây để bắt đầu làm bài thi thử tính giờ 60 phút. Ba bộ đề hoàn toàn không trùng lặp câu hỏi.")
        cols = st.columns(3)
        for idx, ex in enumerate(EXAMS):
            with cols[idx]:
                ex_html = (
                    '<div class="exam-card">'
                    f'<span class="exam-code">MÃ ĐỀ: {ex["code"]}</span>'
                    f'<div class="exam-title">Đề thi thử số {idx + 1}</div>'
                    f'<p class="exam-desc">{ex["description"]}</p>'
                    '</div>'
                )
                st.markdown(ex_html, unsafe_allow_html=True)
                if st.button(f"Bắt đầu thi {ex['code']} →", key=f"sel_ex_{ex['code']}", type="primary", use_container_width=True):
                    start_exam(ex["code"])
                    st.rerun()

        if st.session_state.exam_history:
            st.markdown('<h4 style="margin-top:26px;">📊 Lịch sử làm bài trong phiên này</h4>', unsafe_allow_html=True)
            for item in reversed(st.session_state.exam_history):
                st.markdown(
                    f"- **{item['code']}**: Đúng **{item['correct']}/{item['total']}** câu — Điểm: **{item['score']} / 10**"
                )
        return

    # Đang làm 1 đề cụ thể
    code = st.session_state.active_exam_code
    exam = next(ex for ex in EXAMS if ex["code"] == code)
    exam_qs = exam["questions"]

    elapsed = time.time() - (st.session_state.exam_start_time or time.time())
    remaining = max(0, exam["duration_minutes"] * 60 - elapsed)

    top1, top2, top3 = st.columns([2.2, 1.3, 1.5])
    with top1:
        st.markdown(f'<h4 style="margin:6px 0 0 0;">{exam["title"]}</h4>', unsafe_allow_html=True)
    with top2:
        if st.button("← Đổi đề khác", use_container_width=True):
            st.session_state.active_exam_code = None
            st.session_state.exam_submitted = False
            st.rerun()
    with top3:
        if not st.session_state.exam_submitted:
            render_countdown(remaining)
        else:
            if st.button("🔄 Làm lại đề này", use_container_width=True):
                start_exam(code)
                st.rerun()

    if not st.session_state.exam_submitted:
        with st.form(f"form_exam_{code}"):
            for q in exam_qs:
                q_html = (
                    '<div class="q-card">'
                    f'<div class="q-header"><span class="q-num">Câu {q["num"]} / {len(exam_qs)}</span></div>'
                    f'<div class="q-text">{q["question"]}</div>'
                    '</div>'
                )
                st.markdown(q_html, unsafe_allow_html=True)
                opts = [f"{k}. {v}" for k, v in q["options"].items()]
                st.session_state.exam_answers[q["num"]] = st.radio(
                    f"Câu {q['num']}",
                    opts,
                    index=None,
                    key=f"ex_{code}_{q['num']}",
                    label_visibility="collapsed",
                )

            submitted = st.form_submit_button("📤 Nộp Bài & Xem Điểm + Giải Thích", type="primary", use_container_width=True)
            if submitted:
                correct_count = 0
                for q in exam_qs:
                    ans = st.session_state.exam_answers.get(q["num"])
                    if ans and ans.split(".")[0] == q["answer"]:
                        correct_count += 1
                score_10 = round((correct_count / len(exam_qs)) * 10, 2)
                st.session_state.exam_history.append({
                    "code": code,
                    "correct": correct_count,
                    "total": len(exam_qs),
                    "score": score_10,
                })
                st.session_state.exam_submitted = True
                st.rerun()
    else:
        # Chấm điểm & hiển thị giải thích chi tiết
        correct_count = 0
        unanswered = 0
        for q in exam_qs:
            ans = st.session_state.exam_answers.get(q["num"])
            if not ans:
                unanswered += 1
            elif ans.split(".")[0] == q["answer"]:
                correct_count += 1
        wrong_count = len(exam_qs) - correct_count - unanswered
        score_10 = round((correct_count / len(exam_qs)) * 10, 2)

        s1, s2, s3, s4 = st.columns(4)
        for col, (val, lbl) in zip(
            [s1, s2, s3, s4],
            [
                (f"{score_10} / 10", "Điểm quy đổi"),
                (f"{correct_count} câu", "Trả lời đúng"),
                (f"{wrong_count} câu", "Trả lời sai"),
                (f"{unanswered} câu", "Chưa chọn"),
            ],
        ):
            with col:
                st.markdown(
                    f'<div class="stat-card"><div class="stat-num">{val}</div><div class="stat-label">{lbl}</div></div>',
                    unsafe_allow_html=True,
                )

        st.markdown("<div style='height:14px;'></div>", unsafe_allow_html=True)
        only_wrong = st.checkbox("Chỉ hiển thị những câu làm sai / chưa làm để ôn lại", value=False)

        for q in exam_qs:
            ans = st.session_state.exam_answers.get(q["num"])
            chosen = ans.split(".")[0] if ans else "Chưa chọn"
            right = q["answer"]
            is_correct = chosen == right
            if only_wrong and is_correct:
                continue

            q_html = (
                '<div class="q-card">'
                '<div class="q-header">'
                f'<span class="q-num">Câu {q["num"]}</span>'
                f'<span class="badge-vua">{q["meta"]}</span>'
                '</div>'
                f'<div class="q-text">{q["question"]}</div>'
                '</div>'
            )
            st.markdown(q_html, unsafe_allow_html=True)

            if is_correct:
                st.markdown(
                    f'<div class="exp-correct"><b>✅ Chính xác! Bạn chọn {chosen}.</b><br>'
                    f'<b>💡 Giải thích:</b> {q["explanation"]}</div>',
                    unsafe_allow_html=True,
                )
            else:
                right_text = q["options"].get(right, "")
                st.markdown(
                    f'<div class="exp-wrong"><b>❌ Bạn chọn: {chosen} | Đáp án đúng: {right}. {right_text}</b><br>'
                    f'<b>💡 Giải thích:</b> {q["explanation"]}</div>',
                    unsafe_allow_html=True,
                )


# ==================== CHẠY ỨNG DỤNG ====================
render_navbar()
if st.session_state.page == "home":
    render_home()
elif st.session_state.page == "study":
    render_study()
elif st.session_state.page == "exam":
    render_exam()
