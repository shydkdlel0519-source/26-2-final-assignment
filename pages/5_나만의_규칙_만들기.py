import html
import json

import streamlit as st

st.set_page_config(page_title="나만의 규칙 만들기", page_icon="✨", layout="wide")
st.html("""
<style>
.stApp,[data-testid="stAppViewContainer"]{background:#fffafc!important;color:#253858!important}
.block-container{max-width:1100px}
h1,h2,h3,h4,p,span,label,td,[data-testid="stMarkdownContainer"]{color:#253858!important}
h1{font-size:2.1rem!important}
h2{font-size:1.575rem!important}
h3,[data-testid="stMarkdownContainer"] h3{font-size:1.33rem!important}
p,[data-testid="stMarkdownContainer"] p{font-size:18px!important;line-height:1.45!important}
[data-testid="stWidgetLabel"] label,[data-testid="stCaptionContainer"]{font-size:17px!important}
input{font-size:17px!important}
[role="radiogroup"] label,[role="radiogroup"] label *{font-size:17px!important}
[data-baseweb="select"] [role="button"],[data-baseweb="select"] [role="button"] *{font-size:17px!important}
div[data-testid="stPageLink"] a,div.stButton>button:not([kind="primary"]){background:#fff!important;color:#253858!important;border:2px solid #91aee8!important}
div.stButton>button[kind="primary"]{background:#1d4ed8!important;color:#fff!important}
div.stButton>button[kind="primary"] *{color:#fff!important}
@media print{
  body * { visibility:hidden!important; }
  #print-rule, #print-rule * { visibility:visible!important; }
  #print-rule { position:absolute; left:0; top:0; width:100%; }
}
div[data-testid="stPageLink"] a,div.stButton>button{font-size:15px!important;min-height:45px}
div[data-testid="stPageLink"] a *,div.stButton>button *{font-size:15px!important}
[data-testid="stButton"] button,[data-testid="stButton"] button *,[data-testid="stBaseButton-secondary"],[data-testid="stBaseButton-secondary"] *,[data-testid="stBaseButton-primary"],[data-testid="stBaseButton-primary"] *{font-size:15px!important;line-height:1.15!important}
[data-testid="stSidebar"]{background:#111827!important}
[data-testid="stSidebar"] *{color:#fff!important;font-size:15px!important}
[data-testid="stSidebarNav"] a{background:#111827!important;color:#fff!important;font-size:15px!important}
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
[data-testid="stAppViewContainer"] button,[data-testid="stAppViewContainer"] button *{font-size:28px!important}
[data-testid="stAppViewContainer"] button{min-height:67px!important}
.st-key-reset_button button,.st-key-reset_button button *{font-size:14px!important}
div[data-testid="stPageLink"] a,div[data-testid="stPageLink"] a *{font-size:28px!important;min-height:67px!important}
[data-testid="stButton"] button,[data-testid="stBaseButton-secondary"],[data-testid="stBaseButton-primary"]{font-size:14px!important;line-height:1.15!important;min-height:67px!important;padding:16px 17px!important}
[data-testid="stButton"] button *,[data-testid="stBaseButton-secondary"] *,[data-testid="stBaseButton-primary"] *{font-size:14px!important;line-height:1.15!important}
div[data-testid="stPageLink"] a{font-size:14px!important;min-height:67px!important}
div[data-testid="stPageLink"] a *{font-size:14px!important}
[data-testid="stAppViewContainer"] button,[data-testid="stAppViewContainer"] button p,[data-testid="stAppViewContainer"] button span,[data-testid="stAppViewContainer"] button div,[data-testid="stButton"] button,[data-testid="stButton"] button p,[data-testid="stButton"] button span,[data-testid="stButton"] button div{font-size:14px!important;line-height:1.15!important}
[data-testid="stAppViewContainer"] button{min-height:67px!important;padding:16px 17px!important}
.st-key-reset_button button{font-size:14px!important;line-height:1.15!important;min-height:38px!important;padding:8px 14px!important}
.st-key-reset_button button *{font-size:14px!important;line-height:1.15!important}
.block-container{padding-bottom:5rem!important}
.st-key-reset_button button,.st-key-reset_button button *{font-size:28px!important}
div[data-testid="stPageLink"] a,div[data-testid="stPageLink"] a *{font-size:28px!important}
#print-rule-preview{height:auto!important;max-height:none!important;overflow:visible!important}
div[data-testid="stPageLink"]{width:240px!important}
div[data-testid="stPageLink"] a{width:240px!important;height:56px!important;min-height:56px!important;padding:0 12px!important;
font-size:28px!important;display:flex!important;align-items:center!important;justify-content:center!important;line-height:1.1!important;box-sizing:border-box!important}
div[data-testid="stPageLink"] a *{height:auto!important;min-height:0!important;line-height:1.1!important;font-size:28px!important}
.st-key-reset_button button{font-size:0!important;min-height:72px!important;padding:10px 18px!important;
display:flex!important;align-items:center!important;justify-content:center!important;white-space:nowrap!important}
.st-key-reset_button button *{display:none!important}
.st-key-reset_button button::before{content:"🔄";font-size:42px!important;line-height:1!important;margin-right:10px}
.st-key-reset_button button::after{content:"초기화";font-size:34px!important;line-height:1!important}
</style>
""")
st.page_link("streamlit_app.py", label="🏠 메인으로")
st.title("✨ 나만의 규칙 만들기")

reset_col, _ = st.columns([1, 4])
if reset_col.button("🔄 초기화", key="reset_button", use_container_width=True):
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
            html += "<td style='width:53px;height:53px;border:3px solid #77a;border-radius:14px;text-align:center;font-size:18px;color:#253858'>" + ("□" if (r,c)==(blank_r,blank_c) else str(grid[r][c])) + "</td>"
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
    st.markdown(f"<div style='font-size:39px;text-align:center;padding:14px;color:#253858'>{preview}</div>", unsafe_allow_html=True)
    print_html = f"<h1>규칙 찾기</h1><div style='font-size:39px;text-align:center'>{preview}</div><p>빈칸에 들어갈 그림을 써 보세요.</p>"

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
    blank_index = st.number_input("빈칸 위치", 1, count, 3) - 1
    time_preview_parts = [("□" if i == blank_index else fmt(x)) for i,x in enumerate(times)]
    time_preview = "　".join(time_preview_parts)
    st.markdown(time_preview)
    print_html = f"<h1>{html.escape(destination)}행 {html.escape(transport)} 시간표</h1><div style='font-size:30px'>{html.escape(time_preview)}</div><p>시간표의 규칙을 찾아 빈칸을 채워 보세요.</p>"

st.markdown("---")
st.markdown("## 🖨️ 친구들과 공유하기")
st.markdown(
    "<div id='print-rule-preview' style='background:white;color:#000;width:100%;"
    "height:auto;min-height:130mm;box-sizing:border-box;padding:12mm;"
    "overflow:visible'>"
    f"{print_html}</div>",
    unsafe_allow_html=True,
)
import streamlit.components.v1 as components

print_document = (
    "<!doctype html><html><head><meta charset='utf-8'>"
    "<title>나만의 규칙</title>"
    "<style>"
    "@page{size:A4 portrait;margin:0}"
    "html,body{width:210mm;height:297mm;margin:0;padding:0;background:#fff!important;"
    "font-family:sans-serif;color:#000!important;-webkit-print-color-adjust:exact;"
    "print-color-adjust:exact}"
    "body{overflow:hidden}"
    ".print-rule{width:210mm;height:297mm;box-sizing:border-box;"
    "padding:18mm 20mm;overflow:hidden;background:#fff!important;color:#000!important;"
    "break-inside:avoid;page-break-inside:avoid}"
    ".print-rule *{background:#fff!important;color:#000!important;"
    "box-shadow:none!important;text-shadow:none!important}"
    "table{margin:auto;border-collapse:separate;border-spacing:8px}"
    "h1{margin:0 0 8mm;font-size:32pt}"
    "p{font-size:18pt}"
    "@media print{html,body,.print-rule{background:#fff!important}"
    ".print-rule{break-after:auto;page-break-after:auto}"
    "}"
    "</style></head><body>"
    "<div class='print-rule'>"
    + print_html
    + "</div>"
    + "</body></html>"
)
print_payload = (
    json.dumps(print_document)
    .replace("&", "\\u0026")
    .replace("<", "\\u003c")
    .replace(">", "\\u003e")
)
components.html(
    "<button id='print-button' style='font-size:14px;padding:18px 14px;"
    "min-height:67px;border-radius:12px'>출력하기</button>"
    "<script>"
    f"const printDocument={print_payload};"
    "document.getElementById('print-button').addEventListener('click',()=>{"
    "const printWindow=window.open('', '_blank');"
    "if(!printWindow){return;}"
    "printWindow.document.open();"
    "printWindow.document.write(printDocument);"
    "printWindow.document.close();"
    "printWindow.setTimeout(()=>printWindow.print(),500);"
    "});"
    "</script>",
    height=70,
)
