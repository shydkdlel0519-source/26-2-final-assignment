import sys
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from custom_components.shape_canvas import shape_canvas

st.set_page_config(page_title="도형 칠하기", page_icon="🔷", layout="wide")
st.markdown("""
<style>
.stApp,[data-testid="stAppViewContainer"]{background:#f8f7ff!important;color:#253858!important}
h1,h2,h3,h4,p,span,label,[data-testid="stMarkdownContainer"]{color:#253858!important}
div[data-testid="stPageLink"] a,div.stButton>button:not([kind="primary"]){background:#fff!important;color:#253858!important;border:2px solid #91aee8!important}
div.stButton>button[kind="primary"]{background:#1d4ed8!important;color:#fff!important}
div.stButton>button[kind="primary"] *{color:#fff!important}
</style>
""", unsafe_allow_html=True)
st.page_link("streamlit_app.py", label="🏠 처음으로")
st.title("🔷 도형 칠하기")

if "shape_level" not in st.session_state:
    st.session_state.shape_level = 1
if "shape_streak" not in st.session_state:
    st.session_state.shape_streak = 0
if "shape_answer" not in st.session_state:
    st.session_state.shape_answer = ["white"] * 4
if "shape_feedback" not in st.session_state:
    st.session_state.shape_feedback = ""

red = "#ef4444"
blue = "#2563eb"
palette = [("빨강", red), ("파랑", blue), ("노랑", "#facc15"), ("초록", "#22c55e")]
st.markdown(f"**현재 단계: {st.session_state.shape_level}단계**　　⭐ 연속 정답: {st.session_state.shape_streak}개")

selected_name = st.selectbox("색상 선택", [x[0] for x in palette], index=0)
selected_color = dict(palette)[selected_name]
st.markdown("앞의 도형을 보고 마지막 도형의 칸을 똑같이 칠해요.")

examples = [[red, red, red, red], [blue, blue, blue, blue], [red, blue, red, blue]]
cols = st.columns(4)
for i, col in enumerate(cols[:3]):
    with col:
        st.markdown(f"**도형 {i + 1}**")
        shape_canvas("square", 4, examples[i], 0, False, key=f"shape_example_{i}")
with cols[3]:
    st.markdown("**내 도형**")
    result = shape_canvas("square", 4, st.session_state.shape_answer, selected_color, False, key="shape_target")
    if isinstance(result, dict) and result.get("action") == "paint":
        new_colors = list(st.session_state.shape_answer)
        new_colors[result["index"]] = selected_color
        if new_colors != st.session_state.shape_answer:
            st.session_state.shape_answer = new_colors
            st.session_state.shape_feedback = ""
            st.rerun()

if st.button("✅ 정답 확인", use_container_width=True):
    answer = [red, blue, red, blue]
    if st.session_state.shape_answer == answer:
        st.session_state.shape_streak += 1
        if st.session_state.shape_streak > 0 and st.session_state.shape_streak % 2 == 0:
            st.session_state.shape_level = min(5, st.session_state.shape_level + 1)
        st.session_state.shape_feedback = "correct"
        st.balloons()
    else:
        st.session_state.shape_feedback = "wrong"

if st.session_state.shape_feedback == "correct":
    st.success("🎉 정답이에요! 빨강, 파랑이 차례로 반복됐어요.")
    if st.button("다음 문제 ➡️", use_container_width=True):
        st.session_state.shape_answer = ["white"] * 4
        st.session_state.shape_feedback = ""
        st.rerun()
elif st.session_state.shape_feedback == "wrong":
    st.warning("💡 힌트: 색칠된 부분이 어느 방향으로 움직이고 있는지 살펴보자!")
