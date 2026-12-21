import streamlit as st

st.set_page_config(page_title="규칙 탐험대!", page_icon="🔎", layout="wide")

st.html(
    """
    <style>
    .stApp, [data-testid="stAppViewContainer"] { background: #fffaf0 !important; color: #253858 !important; }
    h1, h2, h3, h4, h5, h6, p, span, label,
    [data-testid="stMarkdownContainer"] { color: #253858 !important; }
    [data-baseweb="tag"], [data-baseweb="input"] * { color: #253858 !important; }
    div.stButton > button:not([kind="primary"]),
    div[data-testid="stPageLink"] a {
        background: #ffffff !important; color: #253858 !important;
        border: 2px solid #91aee8 !important;
    }
    div.stButton > button[kind="primary"] { background: #1d4ed8 !important; color: #ffffff !important; }
    div.stButton > button[kind="primary"] * { color: #ffffff !important; }
    .block-container { max-width: 1100px; padding-top: 4rem; padding-bottom: 3rem; }
    div[data-testid="stPageLink"] a {
        min-height: 160px; border: 3px solid #d9e7ff; border-radius: 17px;
        background: white; padding: 18px; box-shadow: 0 5px 0 #d9e7ff;
        font-size: 15px !important;
        font-weight: 800 !important;
        width: 100% !important;
        box-sizing: border-box;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
    }
    [data-testid="stColumn"] { min-width: 0 !important; }
    [data-testid="stColumn"] > div,
    [data-testid="stColumn"] [data-testid="stVerticalBlock"] { width: 100% !important; }
    div[data-testid="stPageLink"] { width: 100% !important; }
    [data-testid="stPageLink"] a { text-align: center; }
    div[data-testid="stPageLink"] a * { font-size: 15px !important; font-weight: 800 !important; }
    [data-testid="stSidebar"] { background: #111827 !important; }
    [data-testid="stSidebar"] * { color: #ffffff !important; font-size: 15px !important; }
    [data-testid="stSidebarNav"] a { background: #111827 !important; color: #ffffff !important; font-size: 15px !important; }
    div.stButton > button,
    [data-testid="stButton"] button,
    [data-testid="stBaseButton-secondary"],
    [data-testid="stBaseButton-primary"] {
        font-size: 14px !important;
        line-height: 1.15 !important;
        min-height: 67px !important;
        padding: 16px 17px !important;
    }
    div.stButton > button * ,
    [data-testid="stButton"] button *,
    [data-testid="stBaseButton-secondary"] *,
    [data-testid="stBaseButton-primary"] * {
        font-size: 14px !important;
        line-height: 1.15 !important;
    }
    div[data-testid="stPageLink"] a {
        font-size: 14px !important;
        min-height: 163px !important;
    }
    div[data-testid="stPageLink"] a * { font-size: 14px !important; }
    [data-testid="stAppViewContainer"] button,
    [data-testid="stAppViewContainer"] button p,
    [data-testid="stAppViewContainer"] button span,
    [data-testid="stAppViewContainer"] button div,
    [data-testid="stButton"] button,
    [data-testid="stButton"] button p,
    [data-testid="stButton"] button span,
    [data-testid="stButton"] button div,
    [data-testid="stBaseButton-secondary"],
    [data-testid="stBaseButton-secondary"] p,
    [data-testid="stBaseButton-secondary"] span,
    [data-testid="stBaseButton-secondary"] div,
    [data-testid="stBaseButton-primary"],
    [data-testid="stBaseButton-primary"] p,
    [data-testid="stBaseButton-primary"] span,
    [data-testid="stBaseButton-primary"] div {
        font-size: 14px !important;
        line-height: 1.15 !important;
    }
    [data-testid="stAppViewContainer"] button {
        min-height: 67px !important;
        padding: 16px 17px !important;
    }
    div[data-testid="stPageLink"] a {
        min-height:185px !important;
        font-size:32px !important;
    }
    div[data-testid="stPageLink"] a * { font-size:32px !important; }
    [data-testid="stAppViewContainer"] button,
    [data-testid="stAppViewContainer"] button *,
    [data-testid="stButton"] button,
    [data-testid="stButton"] button * { font-size:36px !important; min-height:90px !important; }
    [data-testid="stAppViewContainer"] button,
    [data-testid="stAppViewContainer"] button *,
    [data-testid="stButton"] button,
    [data-testid="stButton"] button *,
    [data-testid="stBaseButton-secondary"],
    [data-testid="stBaseButton-secondary"] *,
    [data-testid="stBaseButton-primary"],
    [data-testid="stBaseButton-primary"] * {
        font-size:28px !important;
    }
    [data-testid="stAppViewContainer"] button { min-height:67px !important; }
    div[data-testid="stPageLink"] a {
        min-height:240px !important; height:240px !important; padding:16px 22px !important;
        white-space:pre-line !important; text-align:center !important;
        align-items:center !important; justify-content:center !important;
        font-size:24px !important; line-height:1.25 !important;
    }
    div[data-testid="stPageLink"] a * {
        font-size:24px !important; line-height:1.25 !important;
    }
    div[data-testid="stPageLink"] a strong {
        font-size:34px !important; line-height:1.25 !important;
    }
    [data-testid="stColumn"] { width: 100% !important; }
    [data-testid="stColumn"] > div { width: 100% !important; }
    [data-testid="column"] { width: 100% !important; }
    </style>
    """
)

st.title("🔎 규칙 탐험대!")
st.markdown("### 숨겨진 규칙을 찾아 나만의 규칙도 만들어 보자!")

activities = [
    ("표 채우기", "🔢", "숫자 사이에 숨어 있는 규칙을 찾아  \n빈칸을 채워요.", "pages/1_표_채우기.py"),
    ("규칙 찾기", "🍎", "반복되는 그림의 순서를 살펴보고  \n빈칸을 채워요.", "pages/2_규칙_찾기.py"),
    ("도형 선택하기", "🔷", "도형들의 규칙을 보고 빈칸에 들어갈  \n도형을 선택해요.", "pages/3_도형_고르기.py"),
    ("시간표 채우기", "🚌", "출발 시각의 규칙을 찾아  \n빈칸을 채워요.", "pages/4_시각표_완성하기.py"),
    ("나만의 규칙 만들기", "✨", "내가 생각한 규칙으로  \n새로운 문제를 만들어요.", "pages/5_나만의_규칙_만들기.py"),
]

cols = st.columns(2)
for i, (name, icon, description, page) in enumerate(activities):
    col = cols[i % 2]
    with col:
        st.page_link(
            page,
            label=f"{icon}  \n**{name}**  \n\n{description}",
            use_container_width=True,
        )
