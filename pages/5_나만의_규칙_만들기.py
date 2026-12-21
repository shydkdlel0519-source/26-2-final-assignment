import streamlit as st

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
  body * { visibility:hidden!important; }
  #print-rule, #print-rule * { visibility:visible!important; }
  #print-rule { position:absolute; left:0; top:0; width:100%; }
}
div[data-testid="stPageLink"] a,div.stButton>button{font-size:32px!important;min-height:64px}
[data-testid="stSidebar"]{background:#111827!important}
[data-testid="stSidebar"] *{color:#fff!important;font-size:21px!important}
[data-testid="stSidebarNav"] a{background:#111827!important;color:#fff!important;font-size:21px!important}
</style>
""", unsafe_allow_html=True)
st.page_link("streamlit_app.py", label="🏠 메인으로")
st.title("✨ 나만의 규칙 만들기")

reset_col, _ = st.columns([1, 4])
if reset_col.button("🔄 초기화", use_container_width=True):
    st.session_state.creator_pattern = ["사과","바나나","사과","바나나"]
    st.rerun()

kind = st.radio("어떤 규칙을 만들까요?", ["표 채우기", "규칙 찾기", "시간표 채우기"], horizontal=True)
print_html = ""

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
    print_html = f"<h1>표 채우기</h1>{html}<p>빈칸의 수를 찾아 써 보세요.</p>"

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
    print_html = f"<h1>규칙 찾기</h1><div style='font-size:55px;text-align:center'>{preview}</div><p>빈칸에 들어갈 그림을 써 보세요.</p>"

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
    time_preview = "　".join(fmt(x) for x in times)
    st.markdown(time_preview)
    print_html = f"<h1>{destination}행 {transport} 시간표</h1><div style='font-size:30px'>{time_preview}</div><p>시간표의 규칙을 찾아 빈칸을 채워 보세요.</p>"

st.markdown("---")
st.markdown("## 🖨️ 친구들과 공유하기")
st.markdown(f'<div id="print-rule" style="background:white;color:black;padding:20px">{print_html}</div>', unsafe_allow_html=True)
import streamlit.components.v1 as components
components.html("<button onclick='window.parent.print()' style='font-size:22px;padding:14px 24px;border-radius:12px'>출력하기</button>", height=70)
