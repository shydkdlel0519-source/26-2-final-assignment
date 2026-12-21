import sys
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from custom_components.shape_canvas import shape_canvas

st.set_page_config(page_title="나만의 규칙 만들기", page_icon="✨", layout="wide")
st.markdown("""
<style>
.stApp,[data-testid="stAppViewContainer"]{background:#fffafc!important;color:#253858!important}
.block-container{max-width:1100px}
h1,h2,h3,h4,p,span,label,td,[data-testid="stMarkdownContainer"]{color:#253858!important}
div[data-testid="stPageLink"] a,div.stButton>button:not([kind="primary"]){background:#fff!important;color:#253858!important;border:2px solid #91aee8!important}
div.stButton>button[kind="primary"]{background:#1d4ed8!important;color:#fff!important}
div.stButton>button[kind="primary"] *{color:#fff!important}
@media print{
  header,[data-testid="stSidebar"],[data-testid="stToolbar"],.stPageLink,.stButton,iframe{display:none!important}
  .block-container{max-width:none;padding:0}.print-area{display:block!important}
}
.print-area{display:none}
div[data-testid="stPageLink"] a,div.stButton>button{font-size:24px!important;min-height:54px}
[data-testid="stSidebar"]{background:#111827!important}
[data-testid="stSidebar"] *{color:#fff!important;font-size:21px!important}
[data-testid="stSidebarNav"] a{background:#111827!important;color:#fff!important;font-size:21px!important}
</style>
""", unsafe_allow_html=True)
st.page_link("streamlit_app.py", label="🏠 처음으로")
st.title("✨ 나만의 규칙 만들기")

reset_col, _ = st.columns([1, 4])
if reset_col.button("🔄 초기화", use_container_width=True):
    st.session_state.creator_pattern = ["사과","바나나","사과","바나나"]
    st.session_state.creator_divisions = 4
    st.rerun()

kind = st.radio("어떤 규칙을 만들까요?", ["표 채우기", "규칙 찾기", "도형 칠하기", "시간표 채우기"], horizontal=True)

if kind == "표 채우기":
    size = st.selectbox("표 크기", [3, 4, 5])
    operation = st.radio("규칙", ["덧셈", "뺄셈"], horizontal=True)
    step = st.number_input("가로로 늘거나 줄어드는 수", 1, 10, 2)
    start = st.number_input("첫 수", 1, 30, 2)
    grid = []
    for r in range(size):
        grid.append([start + r * 1 + c * step if operation == "덧셈" else max(1, start + r * 3 - c * step) for c in range(size)])
    blank_r = st.number_input("빈칸 줄(위에서부터)", 1, size, 1) - 1
    blank_c = st.number_input("빈칸 칸(왼쪽에서부터)", 1, size, 2) - 1
    html = "<table style='margin:auto;border-collapse:separate;border-spacing:10px'>"
    for r in range(size):
        html += "<tr>"
        for c in range(size):
            html += "<td style='width:75px;height:75px;border:3px solid #77a;border-radius:14px;text-align:center;font-size:26px;color:#253858'>" + ("□" if (r,c)==(blank_r,blank_c) else str(grid[r][c])) + "</td>"
        html += "</tr>"
    html += "</table>"
    st.markdown(html, unsafe_allow_html=True)

elif kind == "규칙 찾기":
    icons = {"사과":"🍎","바나나":"🍌","자동차":"🚗","별":"⭐","하트":"❤️","강아지":"🐶","꽃":"🌸"}
    if "creator_pattern" not in st.session_state:
        st.session_state.creator_pattern = ["사과","바나나","사과","바나나"]
    chosen = st.selectbox("그림 추가", list(icons))
    c1,c2,c3 = st.columns(3)
    if c1.button("➕ 그림 추가", use_container_width=True):
        st.session_state.creator_pattern.append(chosen)
        st.rerun()
    if c2.button("⬅️ 마지막 삭제", use_container_width=True):
        if st.session_state.creator_pattern:
            st.session_state.creator_pattern.pop()
            st.rerun()
    if c3.button("🔄 처음 규칙으로", use_container_width=True):
        st.session_state.creator_pattern = ["사과","바나나","사과","바나나"]
        st.rerun()
    preview = " ".join(icons[x] for x in st.session_state.creator_pattern) + "  □"
    st.markdown(f"<div style='font-size:55px;text-align:center;padding:20px;color:#253858'>{preview}</div>", unsafe_allow_html=True)

elif kind == "도형 칠하기":
    shape = st.selectbox("도형", ["square","circle","triangle"], format_func=lambda x: {"square":"사각형","circle":"원","triangle":"삼각형"}[x])
    if "creator_divisions" not in st.session_state:
        st.session_state.creator_divisions = 4
    colors = [("#ef4444","#ef4444"),("#2563eb","#2563eb"),("#22c55e","#22c55e"),("#facc15","#facc15")]
    color_name = st.selectbox("면에 칠할 색", [x[0] for x in colors])
    color_hex = dict(colors)[color_name]
    segment_colors = ["white"] * st.session_state.creator_divisions
    result = shape_canvas(shape, st.session_state.creator_divisions, segment_colors, color_hex, True, key="creator_shape")
    if isinstance(result, dict) and result.get("action") == "split":
        st.session_state.creator_divisions = min(8, st.session_state.creator_divisions + 1)
        st.rerun()

else:
    transport = st.selectbox("이동수단", ["버스","배","비행기"])
    destination = st.text_input("행선지", "서울")
    count = st.slider("시간표 항목 수", 3, 8, 5)
    interval = st.selectbox("시간 간격", [60,30,10], format_func=lambda x:f"{x}분")
    start_h = st.selectbox("오전/오후", ["오전 8시","오전 9시","오전 10시","오후 1시","오후 2시","오후 3시"])
    h = int(start_h.split()[-1].replace("시",""))
    if start_h.startswith("오후") and h != 12:
        h += 12
    start = h * 60
    times = [start + i * interval for i in range(count)]
    def fmt(m):
        hh=m//60; mm=m%60
        period="오전" if hh<12 else "오후"
        dh=hh if hh<=12 else hh-12
        return f"{period} {dh}:{mm:02d}"
    st.markdown(f"### {destination}행 {transport} 시간표")
    st.markdown("　".join(fmt(x) for x in times))

st.markdown("---")
st.markdown("## 🖨️ 친구들과 공유하기")
st.markdown('<div class="print-area"><h1>나만의 규칙 문제</h1><p>위에 만든 규칙을 풀어 보세요.</p></div>', unsafe_allow_html=True)
import streamlit.components.v1 as components
components.html("<button onclick='window.parent.print()' style='font-size:22px;padding:14px 24px;border-radius:12px'>출력하기</button>", height=70)
