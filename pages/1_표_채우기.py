import random
import streamlit as st

st.set_page_config(page_title="표 채우기", page_icon="🔢", layout="wide")
st.html("""
<style>
.stApp,[data-testid="stAppViewContainer"]{background:#f7fbff!important;color:#253858!important}
h1,h2,h3,h4,p,span,label,[data-testid="stMarkdownContainer"]{color:#253858!important}
h1{font-size:2.1rem!important}
h2{font-size:1.575rem!important}
h3,[data-testid="stMarkdownContainer"] h3{font-size:1.33rem!important}
p,[data-testid="stMarkdownContainer"] p{font-size:18px!important;line-height:1.45!important}
[data-testid="stWidgetLabel"] label,[data-testid="stCaptionContainer"]{font-size:17px!important}
input{font-size:17px!important}
[role="radiogroup"] label,[role="radiogroup"] label *{font-size:17px!important}
div[data-testid="stPageLink"] a,div.stButton>button:not([kind="primary"]){background:#fff!important;color:#253858!important;border:2px solid #91aee8!important}
div.stButton>button[kind="primary"]{background:#1d4ed8!important;color:#fff!important}
div.stButton>button[kind="primary"] *{color:#fff!important}
button{font-size:15px!important}
div[data-testid="stPageLink"] a,div.stButton>button{font-size:15px!important;min-height:45px}
div[data-testid="stPageLink"] a *,div.stButton>button *{font-size:15px!important}
[data-testid="stButton"] button,[data-testid="stButton"] button *,[data-testid="stBaseButton-secondary"],[data-testid="stBaseButton-secondary"] *,[data-testid="stBaseButton-primary"],[data-testid="stBaseButton-primary"] *{font-size:15px!important;line-height:1.15!important}
[data-testid="stSidebar"]{background:#111827!important}
[data-testid="stSidebar"] *{color:#fff!important;font-size:15px!important}
[data-testid="stSidebarNav"] a{background:#111827!important;color:#fff!important;font-size:15px!important}
.hint-box{background:#fff!important;color:#000!important;border:3px solid #253858;border-radius:16px;padding:18px;font-size:14px!important;font-weight:700}
.hint-box *{color:#000!important;font-size:17px!important}
[data-testid="stAlertSuccess"],[data-testid="stAlertSuccess"] *{color:#fff!important}
.st-key-reset_button button,.st-key-reset_button button *{font-size:14px!important}
[data-testid="stAppViewContainer"] button,[data-testid="stAppViewContainer"] button *{font-size:28px!important}
[data-testid="stAppViewContainer"] button{min-height:67px!important}
div[data-testid="stPageLink"] a,div[data-testid="stPageLink"] a *{font-size:28px!important;min-height:67px!important}
[data-testid="stButton"] button,[data-testid="stBaseButton-secondary"],[data-testid="stBaseButton-primary"]{font-size:14px!important;line-height:1.15!important;min-height:67px!important;padding:16px 17px!important}
[data-testid="stButton"] button *,[data-testid="stBaseButton-secondary"] *,[data-testid="stBaseButton-primary"] *{font-size:14px!important;line-height:1.15!important}
div[data-testid="stPageLink"] a{font-size:14px!important;min-height:67px!important}
div[data-testid="stPageLink"] a *{font-size:14px!important}
[data-testid="stAppViewContainer"] button,[data-testid="stAppViewContainer"] button p,[data-testid="stAppViewContainer"] button span,[data-testid="stAppViewContainer"] button div,[data-testid="stButton"] button,[data-testid="stButton"] button p,[data-testid="stButton"] button span,[data-testid="stButton"] button div{font-size:14px!important;line-height:1.15!important}
[data-testid="stAppViewContainer"] button{min-height:67px!important;padding:16px 17px!important}
.st-key-reset_button button{font-size:14px!important;line-height:1.15!important;min-height:38px!important;padding:8px 14px!important}
.st-key-reset_button button *{font-size:14px!important;line-height:1.15!important}
h1{font-size:2.7rem!important}
h2{font-size:2.0rem!important}
h3,[data-testid="stMarkdownContainer"] h3{font-size:1.7rem!important}
p,[data-testid="stMarkdownContainer"] p{font-size:24px!important;line-height:1.45!important}
[data-testid="stWidgetLabel"] label,[data-testid="stCaptionContainer"]{font-size:22px!important}
input{font-size:22px!important}
[data-testid="stAppViewContainer"] button,[data-testid="stAppViewContainer"] button *{font-size:36px!important;line-height:1.15!important}
[data-testid="stAppViewContainer"] button{min-height:90px!important;padding:14px 22px!important}
div[data-testid="stPageLink"] a,div[data-testid="stPageLink"] a *{font-size:36px!important;min-height:96px!important}
.st-key-reset_button button,.st-key-reset_button button *{font-size:20px!important;line-height:1.15!important}
.st-key-reset_button button{min-height:54px!important;padding:8px 14px!important}
.st-key-reset_button button,.st-key-reset_button button *{font-size:28px!important}
div[data-testid="stPageLink"] a,div[data-testid="stPageLink"] a *{font-size:28px!important}
[data-testid="stAppViewContainer"] button{min-height:72px!important}
[data-testid="stAppViewContainer"] [data-testid="stNumberInputContainer"] input{height:72px!important;font-size:28px!important;text-align:center!important}
[data-testid="stNumberInputContainer"]{max-width:220px!important;overflow:visible!important}
[data-testid="stNumberInputContainer"] [data-testid^="stNumberInputStep"]{
height:36px!important;min-height:36px!important;width:36px!important;padding:0!important;
align-self:center!important;top:auto!important;bottom:auto!important;font-size:24px!important;
line-height:36px!important
}
[data-testid="stNumberInputContainer"] [data-testid^="stNumberInputStep"] *{
font-size:24px!important;line-height:36px!important
}
.stMarkdown table td{font-size:32px!important;width:110px!important;height:110px!important}
div[data-testid="stPageLink"]{width:240px!important}
div[data-testid="stPageLink"] a{width:240px!important;height:56px!important;min-height:56px!important;padding:0 12px!important;
font-size:28px!important;display:flex!important;align-items:center!important;justify-content:center!important;line-height:1.1!important;box-sizing:border-box!important}
div[data-testid="stPageLink"] a *{height:auto!important;min-height:0!important;line-height:1.1!important;font-size:28px!important}
.st-key-reset_button button{font-size:0!important;min-height:72px!important;padding:10px 18px!important;
display:flex!important;align-items:center!important;justify-content:center!important;white-space:nowrap!important}
.st-key-reset_button button *{display:none!important}
.st-key-reset_button button::before{content:"🔄";font-size:42px!important;line-height:1!important;margin-right:10px}
.st-key-reset_button button::after{content:"초기화";font-size:34px!important;line-height:1!important}
.st-key-reset_answer button{font-size:0!important;min-height:78px!important;padding:10px 18px!important;
display:flex!important;align-items:center!important;justify-content:center!important;white-space:nowrap!important}
.st-key-reset_answer button *{display:none!important}
.st-key-reset_answer button::before{content:"✅";font-size:42px!important;line-height:1!important;margin-right:10px}
.st-key-reset_answer button::after{content:"정답 확인";font-size:34px!important;line-height:1!important}
</style>
""")
st.page_link("streamlit_app.py", label="🏠 메인으로")
st.title("🔢 표 채우기")

reset_col, _ = st.columns([1, 4])
if reset_col.button("🔄 초기화", key="reset_button", use_container_width=True):
    st.session_state.table_level = 1
    st.session_state.table_streak = 0
    st.session_state.table_problem = make_problem(1) if "make_problem" in globals() else None
    st.session_state.table_feedback = ""
    for key in list(st.session_state.keys()):
        if key.startswith("table_answer_"):
            del st.session_state[key]
    st.rerun()

if "table_level" not in st.session_state:
    st.session_state.table_level = 1
if "table_streak" not in st.session_state:
    st.session_state.table_streak = 0
if "table_problem" not in st.session_state:
    st.session_state.table_problem = None
if "table_feedback" not in st.session_state:
    st.session_state.table_feedback = ""


def make_problem(level):
    size = 3 if level <= 4 else 4 if level <= 5 else 5
    step = 1 if level == 1 else 2 if level == 2 else 3 if level == 3 else random.choice([1, 2, 3, 4])
    operation = "덧셈" if level < 4 or random.random() < 0.65 else "뺄셈"
    grid = []
    for r in range(size):
        start = random.randint(1, 5) + r * random.randint(0, 2)
        if operation == "덧셈":
            row = [start + c * step for c in range(size)]
        else:
            start = random.randint(max(step * (size - 1) + 1, 8), 30)
            row = [start - c * step for c in range(size)]
        grid.append(row)
    flat = [(r, c) for r in range(size) for c in range(size)]
    blank_count = 1 if level <= 3 else 2 if level <= 5 else 3
    blanks = sorted(random.sample(flat, blank_count))
    return {"size": size, "grid": grid, "blanks": blanks, "operation": operation, "step": step}


if st.session_state.table_problem is None:
    st.session_state.table_problem = make_problem(st.session_state.table_level)

p = st.session_state.table_problem
st.markdown(f"**현재 단계: {st.session_state.table_level}단계**　　⭐ 연속 정답: {st.session_state.table_streak}개")
st.markdown("각 줄을 가로로 읽고 빈칸의 수를 찾아보세요.")

answers = {}
table_html = "<table style='margin:auto;border-collapse:separate;border-spacing:12px'>"
for r in range(p["size"]):
    table_html += "<tr>"
    for c in range(p["size"]):
        if (r, c) in p["blanks"]:
            table_html += f"<td style='width:110px;height:110px;border:4px dashed #6284ff;border-radius:18px;background:white;text-align:center;vertical-align:middle;font-size:32px;font-weight:bold;color:#253858'>?</td>"
        else:
            table_html += f"<td style='width:110px;height:110px;border:3px solid #90b8ff;border-radius:18px;background:white;text-align:center;vertical-align:middle;font-size:32px;font-weight:bold;color:#253858'>{p['grid'][r][c]}</td>"
    table_html += "</tr>"
table_html += "</table>"
st.markdown(table_html, unsafe_allow_html=True)

st.subheader("빈칸에 들어갈 수")
blank_cols = st.columns(max(1, len(p["blanks"])))
for i, (r, c) in enumerate(p["blanks"]):
    answers[(r, c)] = blank_cols[i % len(blank_cols)].number_input(
        f"{r + 1}줄 {c + 1}칸", min_value=0, max_value=99, value=0, step=1, key=f"table_answer_{r}_{c}"
    )

if st.button("✅ 정답 확인", key="reset_answer", use_container_width=True):
    correct = all(answers[(r, c)] == p["grid"][r][c] for r, c in p["blanks"])
    if correct:
        st.session_state.table_streak += 1
        if st.session_state.table_streak > 0 and st.session_state.table_streak % 2 == 0:
            st.session_state.table_level = min(6, st.session_state.table_level + 1)
        st.session_state.table_feedback = "correct"
        st.balloons()
    else:
        st.session_state.table_feedback = "wrong"

if st.session_state.table_feedback == "correct":
    st.markdown('<div style="background:#15803d!important;color:#fff!important;border-radius:16px;padding:18px;font-size:17px;font-weight:700">🎉 잘했어요! 가로로 숫자가 일정한 만큼 변했나요?</div>', unsafe_allow_html=True)
    if st.button("다음 문제 ➡️", use_container_width=True):
        st.session_state.table_problem = make_problem(st.session_state.table_level)
        st.session_state.table_feedback = ""
        st.rerun()
elif st.session_state.table_feedback == "wrong":
    st.markdown("<div class='hint-box'>💡 힌트: 왼쪽에서 오른쪽으로 숫자가 얼마나 커지거나 작아지는지 살펴볼까요?</div>", unsafe_allow_html=True)
