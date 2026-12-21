import random
import streamlit as st

st.set_page_config(page_title="시간표 채우기", page_icon="🚌", layout="wide")
st.html("""
<style>
.stApp,[data-testid="stAppViewContainer"]{background:#f5fff8!important;color:#253858!important}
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
div.stButton>button{font-size:15px!important}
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
</style>
""")
st.page_link("streamlit_app.py", label="🏠 메인으로")
st.title("🚌 시간표 채우기")

reset_col, _ = st.columns([1, 4])
if reset_col.button("🔄 초기화", key="reset_button", use_container_width=True):
    st.session_state.time_level = 1
    st.session_state.time_streak = 0
    st.session_state.time_problem = None
    st.session_state.time_selected = {}
    st.session_state.time_feedback = ""
    st.rerun()

if "time_level" not in st.session_state:
    st.session_state.time_level = 1
if "time_streak" not in st.session_state:
    st.session_state.time_streak = 0
if "time_problem" not in st.session_state:
    st.session_state.time_problem = None
if "time_feedback" not in st.session_state:
    st.session_state.time_feedback = ""
if "time_selected" not in st.session_state:
    st.session_state.time_selected = {}


def fmt(minutes):
    h = minutes // 60
    m = minutes % 60
    period = "오전" if h < 12 else "오후"
    display_h = h if h <= 12 else h - 12
    return f"{period} {display_h}:{m:02d}"


def make_time_problem(level):
    interval = 60 if level == 1 else 30 if level == 2 else 10
    start = random.choice([8 * 60, 9 * 60, 10 * 60])
    count = 5
    times = [start + i * interval for i in range(count)]
    blank_positions = random.sample(range(1, count - 1), 1)
    answer = times[blank_positions[0]]
    candidates = {answer}
    while len(candidates) < 4:
        candidates.add(answer + random.choice([-60, -30, -10, 10, 30, 60]))
    candidates = [x for x in candidates if 0 <= x < 24 * 60]
    if len(candidates) < 4:
        candidates = list({answer, answer + interval, answer - interval, answer + 2 * interval})
    random.shuffle(candidates)
    return {"times": times, "blanks": blank_positions, "answer": answer, "choices": candidates[:4], "interval": interval}


if st.session_state.time_problem is None:
    st.session_state.time_problem = make_time_problem(st.session_state.time_level)
p = st.session_state.time_problem
st.markdown(f"**현재 단계: {st.session_state.time_level}단계**　　⭐ 연속 정답: {st.session_state.time_streak}개")
st.markdown("### 🚌 서울행 버스 시간표")

cols = st.columns(len(p["times"]))
for i, col in enumerate(cols):
    with col:
        if i in p["blanks"]:
            value = st.session_state.time_selected.get(i)
            col.markdown(f"<div style='border:4px dashed #60a5fa;border-radius:18px;height:95px;text-align:center;padding:18px;font-size:14px;background:white;color:#253858'>{value or '빈칸'}</div>", unsafe_allow_html=True)
        else:
            col.markdown(f"<div style='border:3px solid #86efac;border-radius:18px;height:95px;text-align:center;padding:15px;font-size:14px;background:white;color:#253858'>{fmt(p['times'][i])}</div>", unsafe_allow_html=True)

st.markdown("#### 알맞은 시각을 선택해요")
choice_cols = st.columns(4)
for i, minutes in enumerate(p["choices"]):
    if choice_cols[i].button(fmt(minutes), use_container_width=True):
        for blank in p["blanks"]:
            st.session_state.time_selected[blank] = fmt(minutes)
        st.session_state.time_selected["_minutes"] = minutes
        st.session_state.time_feedback = ""
        st.rerun()

if st.button("✅ 정답 확인", use_container_width=True):
    if "_minutes" not in st.session_state.time_selected:
        st.warning("먼저 시각을 선택해 주세요.")
    elif st.session_state.time_selected["_minutes"] == p["answer"]:
        st.session_state.time_streak += 1
        if st.session_state.time_streak > 0 and st.session_state.time_streak % 2 == 0:
            st.session_state.time_level = min(3, st.session_state.time_level + 1)
        st.session_state.time_feedback = "correct"
        st.balloons()
    else:
        st.session_state.time_feedback = "wrong"

if st.session_state.time_feedback == "correct":
    st.markdown('<div style="background:#15803d!important;color:#fff!important;border-radius:16px;padding:18px;font-size:17px;font-weight:700">🎉 정답이에요! 버스는 일정한 시간 간격으로 출발해요.</div>', unsafe_allow_html=True)
    if st.button("다음 문제 ➡️", use_container_width=True):
        st.session_state.time_problem = make_time_problem(st.session_state.time_level)
        st.session_state.time_selected = {}
        st.session_state.time_feedback = ""
        st.rerun()
elif st.session_state.time_feedback == "wrong":
    st.markdown("<div class='hint-box'>💡 힌트: 앞의 버스와 다음 버스는 몇 분 차이일까?</div>", unsafe_allow_html=True)
