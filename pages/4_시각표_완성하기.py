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
.st-key-reset_button button,.st-key-reset_button button *{font-size:28px!important}
h1{font-size:3.1rem!important}
h2{font-size:2.4rem!important}
h3,[data-testid="stMarkdownContainer"] h3{font-size:2.0rem!important}
p,[data-testid="stMarkdownContainer"] p{font-size:28px!important}
[data-testid="stWidgetLabel"] label,[data-testid="stMarkdownContainer"] p{font-size:26px!important}
.time-card{font-size:26px!important}
div[data-testid="stPageLink"]{width:240px!important}
div[data-testid="stPageLink"] a{width:240px!important;height:56px!important;min-height:56px!important;padding:0 12px!important;
font-size:28px!important;display:flex!important;align-items:center!important;justify-content:center!important;line-height:1.1!important;box-sizing:border-box!important}
div[data-testid="stPageLink"] a *{height:auto!important;min-height:0!important;line-height:1.1!important;font-size:28px!important}
.st-key-reset_button button{font-size:0!important;min-height:72px!important;padding:10px 18px!important;
display:flex!important;align-items:center!important;justify-content:center!important;white-space:nowrap!important}
.st-key-reset_button button *{display:none!important}
.st-key-reset_button button::before{content:"🔄";font-size:42px!important;line-height:1!important;margin-right:10px}
.st-key-reset_button button::after{content:"초기화";font-size:34px!important;line-height:1!important}
.st-key-time_choice_0 button,.st-key-time_choice_0 button *,
.st-key-time_choice_1 button,.st-key-time_choice_1 button *,
.st-key-time_choice_2 button,.st-key-time_choice_2 button *,
.st-key-time_choice_3 button,.st-key-time_choice_3 button *,
.st-key-time_answer button,.st-key-time_answer button *{
font-size:34px!important;line-height:1.05!important
}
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

selected_time_key = None
for i, minutes in enumerate([]):
    pass
st.html("""
<style>
[data-testid="stAppViewContainer"] button,[data-testid="stAppViewContainer"] button *{font-size:28px!important}
</style>
""")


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
            col.markdown(f"<div class='time-card' style='border:4px dashed #60a5fa;border-radius:18px;height:95px;text-align:center;padding:18px;font-size:26px;background:white;color:#253858'>{value or '빈칸'}</div>", unsafe_allow_html=True)
        else:
            col.markdown(f"<div class='time-card' style='border:3px solid #86efac;border-radius:18px;height:95px;text-align:center;padding:15px;font-size:26px;background:white;color:#253858'>{fmt(p['times'][i])}</div>", unsafe_allow_html=True)

st.markdown("#### 알맞은 시각을 선택해요")
choice_cols = st.columns(4)
for i, minutes in enumerate(p["choices"]):
    if choice_cols[i].button(fmt(minutes), key=f"time_choice_{i}", use_container_width=True):
        for blank in p["blanks"]:
            st.session_state.time_selected[blank] = fmt(minutes)
        st.session_state.time_selected["_minutes"] = minutes
        st.session_state.time_feedback = ""
        st.rerun()

selected_minutes = st.session_state.time_selected.get("_minutes")
selected_time_index = p["choices"].index(selected_minutes) if selected_minutes in p["choices"] else None
if selected_time_index is not None:
    st.html(f"""
    <style>
    .st-key-time_choice_{selected_time_index} button,
    .st-key-time_choice_{selected_time_index} button * {{
        background:#111827!important;color:#fff!important;border-color:#111827!important;
        font-size:34px!important;
    }}
    </style>
    """)
    st.markdown(f"<div style='text-align:center;font-size:28px;font-weight:800'>{selected_time_index + 1}번 선택됨</div>", unsafe_allow_html=True)

if st.button("✅ 정답 확인", key="time_answer", use_container_width=True):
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
    interval = p["interval"]
    if interval % 60 == 0:
        interval_text = f"{interval // 60}시간"
    elif interval >= 60:
        hours = interval // 60
        minutes = interval % 60
        interval_text = f"{hours}시간 {minutes}분"
    else:
        interval_text = f"{interval}분"
    st.markdown(
        f'<div style="background:#15803d!important;color:#fff!important;border-radius:16px;padding:18px;font-size:28px;font-weight:700">🎉 정답! 제시된 시각은 {interval_text} 간격으로 나타나요.</div>',
        unsafe_allow_html=True,
    )
    if st.button("다음 문제 ➡️", use_container_width=True):
        st.session_state.time_problem = make_time_problem(st.session_state.time_level)
        st.session_state.time_selected = {}
        st.session_state.time_feedback = ""
        st.rerun()
elif st.session_state.time_feedback == "wrong":
    st.markdown("<div class='hint-box'>💡 힌트: 앞의 버스와 다음 버스는 몇 분 차이일까?</div>", unsafe_allow_html=True)
