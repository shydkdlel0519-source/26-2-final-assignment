import random
import streamlit as st

st.set_page_config(page_title="규칙 찾기", page_icon="🍎", layout="wide")
st.html("""
<style>
.stApp,[data-testid="stAppViewContainer"]{background:#fffaf5!important;color:#253858!important}
h1,h2,h3,h4,p,span,label,[data-testid="stMarkdownContainer"]{color:#253858!important}
h1{font-size:3rem!important}
h2{font-size:2.25rem!important}
h3,[data-testid="stMarkdownContainer"] h3{font-size:1.9rem!important}
p,[data-testid="stMarkdownContainer"] p{font-size:26px!important;line-height:1.45!important}
[data-testid="stWidgetLabel"] label,[data-testid="stCaptionContainer"]{font-size:24px!important}
input{font-size:24px!important}
[role="radiogroup"] label,[role="radiogroup"] label *{font-size:24px!important}
div[data-testid="stPageLink"] a,div.stButton>button:not([kind="primary"]){background:#fff!important;color:#253858!important;border:2px solid #91aee8!important}
div.stButton>button[kind="primary"]{background:#1d4ed8!important;color:#fff!important}
div.stButton>button[kind="primary"] *{color:#fff!important}
div.stButton>button{font-size:32px!important;height:90px}
div[data-testid="stPageLink"] a,div.stButton>button{font-size:32px!important;min-height:64px}
div[data-testid="stPageLink"] a *,div.stButton>button *{font-size:32px!important}
[data-testid="stButton"] button,[data-testid="stButton"] button *,
[data-testid="stBaseButton-secondary"],[data-testid="stBaseButton-secondary"] *,
[data-testid="stBaseButton-primary"],[data-testid="stBaseButton-primary"] *{
font-size:48px!important;line-height:1.15!important
}
[data-testid="stButton"] button{font-size:48px!important;min-height:112px!important}
[data-testid="stButton"] button,[data-testid="stBaseButton-secondary"],[data-testid="stBaseButton-primary"]{font-size:64px!important;line-height:1.05!important;min-height:132px!important;padding:18px 24px!important}
[data-testid="stButton"] button *,[data-testid="stBaseButton-secondary"] *,[data-testid="stBaseButton-primary"] *{font-size:64px!important;line-height:1.05!important}
div[data-testid="stPageLink"] a{font-size:40px!important;min-height:96px!important}
div[data-testid="stPageLink"] a *{font-size:40px!important}
[data-testid="stAppViewContainer"] button,[data-testid="stAppViewContainer"] button p,[data-testid="stAppViewContainer"] button span,[data-testid="stAppViewContainer"] button div,[data-testid="stButton"] button,[data-testid="stButton"] button p,[data-testid="stButton"] button span,[data-testid="stButton"] button div{font-size:64px!important;line-height:1.05!important}
[data-testid="stAppViewContainer"] button{min-height:132px!important;padding:18px 24px!important}
[data-testid="stWidgetLabel"] label{font-size:22px!important}
[data-testid="stSidebar"]{background:#111827!important}
[data-testid="stSidebar"] *{color:#fff!important;font-size:21px!important}
[data-testid="stSidebarNav"] a{background:#111827!important;color:#fff!important;font-size:21px!important}
.hint-box{background:#fff!important;color:#000!important;border:3px solid #253858;border-radius:16px;padding:18px;font-size:28px!important;font-weight:700}
.hint-box *{color:#000!important;font-size:24px!important}
[data-testid="stAlertSuccess"],[data-testid="stAlertSuccess"] *{color:#fff!important}
</style>
""")
st.page_link("streamlit_app.py", label="🏠 메인으로")
st.title("🍎 그림 규칙 찾기")

reset_col, _ = st.columns([1, 4])
if reset_col.button("🔄 초기화", use_container_width=True):
    st.session_state.pattern_level = 1
    st.session_state.pattern_streak = 0
    st.session_state.pattern_problem = None
    st.session_state.pattern_selected = None
    st.session_state.pattern_feedback = ""
    st.rerun()

if "pattern_level" not in st.session_state:
    st.session_state.pattern_level = 1
if "pattern_streak" not in st.session_state:
    st.session_state.pattern_streak = 0
if "pattern_problem" not in st.session_state:
    st.session_state.pattern_problem = None
if "pattern_selected" not in st.session_state:
    st.session_state.pattern_selected = None
if "pattern_feedback" not in st.session_state:
    st.session_state.pattern_feedback = ""

icons = {"사과":"🍎","바나나":"🍌","자동차":"🚗","별":"⭐","하트":"❤️","강아지":"🐶","꽃":"🌸"}

def make_pattern(level):
    kind_count = 2 if level <= 2 else 3 if level <= 4 else 4
    names = list(icons)[:kind_count]
    repeats = 2 if level <= 2 else 3 if level <= 4 else 4
    sequence = (names * ((repeats + kind_count - 1) // kind_count + 1))[:repeats * kind_count]
    blank = random.choice(range(kind_count, len(sequence)))
    # Keep the visible prefix long enough to reveal the repeating set.
    answer = sequence[blank]
    pool = list(icons)
    choices = random.sample([n for n in pool if n not in names], 4 - len(names)) + names
    choices = choices[:4]
    random.shuffle(choices)
    choices = list(dict.fromkeys(choices))
    while len(choices) < 4:
        choices.append(random.choice([n for n in pool if n not in choices]))
    if answer not in choices:
        choices[random.randrange(len(choices))] = answer
    random.shuffle(choices)
    return {"pattern": names, "sequence": sequence, "blank": blank, "answer": answer, "choices": choices}

if st.session_state.pattern_problem is None:
    st.session_state.pattern_problem = make_pattern(st.session_state.pattern_level)
p = st.session_state.pattern_problem
st.markdown(f"**현재 단계: {st.session_state.pattern_level}단계**　　⭐ 연속 정답: {st.session_state.pattern_streak}개")
st.markdown("### 빈칸에 들어갈 그림을 골라요!")

for idx, name in enumerate(p["sequence"]):
    if idx == p["blank"]:
        st.session_state.setdefault("pattern_blank_placeholder", "?")

cols = st.columns(len(p["sequence"]))
for i, col in enumerate(cols):
    with col:
        if i == p["blank"]:
            chosen = st.session_state.pattern_selected
            st.markdown(f"<div style='height:95px;border:5px dashed #627cff;border-radius:20px;background:white;text-align:center;font-size:55px;color:#253858'>{icons[chosen] if chosen else '?'}</div>", unsafe_allow_html=True)
        else:
            st.markdown(f"<div style='height:95px;border:3px solid #b9d4ff;border-radius:20px;background:white;text-align:center;font-size:55px;color:#253858'>{icons[p['sequence'][i]]}</div>", unsafe_allow_html=True)

st.markdown("#### 그림 후보")
choice_cols = st.columns(len(p["choices"]))
for i, name in enumerate(p["choices"]):
    if choice_cols[i].button(f"{icons[name]}\n{name}", key=f"pattern_choice_{i}", use_container_width=True):
        st.session_state.pattern_selected = name
        st.session_state.pattern_feedback = ""
        st.rerun()

if st.button("✅ 정답 확인", use_container_width=True):
    if st.session_state.pattern_selected is None:
        st.warning("먼저 그림을 선택해 주세요.")
    elif st.session_state.pattern_selected == p["answer"]:
        st.session_state.pattern_streak += 1
        if st.session_state.pattern_streak > 0 and st.session_state.pattern_streak % 2 == 0:
            st.session_state.pattern_level = min(5, st.session_state.pattern_level + 1)
        st.session_state.pattern_feedback = "correct"
        st.balloons()
    else:
        st.session_state.pattern_feedback = "wrong"

if st.session_state.pattern_feedback == "correct":
    group = " - ".join(p["pattern"])
    st.markdown(f'<div style="background:#15803d!important;color:#fff!important;border-radius:16px;padding:18px;font-size:24px;font-weight:700">🎉 정답! 반복 세트는 {group}예요.</div>', unsafe_allow_html=True)
    st.markdown("<div style='border:4px solid red;border-radius:18px;padding:12px;text-align:center;font-size:32px'>" + " ".join(icons[n] for n in p["pattern"]) + "</div>", unsafe_allow_html=True)
    if st.button("다음 문제 ➡️", use_container_width=True):
        st.session_state.pattern_problem = make_pattern(st.session_state.pattern_level)
        st.session_state.pattern_selected = None
        st.session_state.pattern_feedback = ""
        st.rerun()
elif st.session_state.pattern_feedback == "wrong":
    st.markdown("<div class='hint-box'>💡 힌트: 처음에 나온 그림들이 어떤 순서로 반복되는지 살펴보자!</div>", unsafe_allow_html=True)
