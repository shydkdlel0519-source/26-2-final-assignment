import random
import html

import streamlit as st

st.set_page_config(page_title="도형 선택하기", page_icon="🔷", layout="wide")
st.html("""
<style>
.stApp,[data-testid="stAppViewContainer"]{background:#f8f7ff!important;color:#253858!important}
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
.shape-card{background:white;border:3px solid #b9c7e8;border-radius:14px;text-align:center;padding:8px;min-height:210px}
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
div[data-testid="stPageLink"]{width:240px!important}
div[data-testid="stPageLink"] a{width:240px!important;height:56px!important;min-height:56px!important;padding:0 12px!important;
font-size:28px!important;display:flex!important;align-items:center!important;justify-content:center!important;line-height:1.1!important;box-sizing:border-box!important}
div[data-testid="stPageLink"] a *{height:auto!important;min-height:0!important;line-height:1.1!important;font-size:28px!important}
.st-key-reset_button button{font-size:0!important;min-height:72px!important;padding:10px 18px!important;
display:flex!important;align-items:center!important;justify-content:center!important;white-space:nowrap!important}
.st-key-reset_button button *{display:none!important}
.st-key-reset_button button::before{content:"🔄";font-size:42px!important;line-height:1!important;margin-right:10px}
.st-key-reset_button button::after{content:"초기화";font-size:34px!important;line-height:1!important}
.st-key-shape_choice_0 button,.st-key-shape_choice_0 button *,
.st-key-shape_choice_1 button,.st-key-shape_choice_1 button *,
.st-key-shape_choice_2 button,.st-key-shape_choice_2 button *,
.st-key-shape_choice_3 button,.st-key-shape_choice_3 button *,
.st-key-shape_answer button,.st-key-shape_answer button *,
.st-key-shape_next button,.st-key-shape_next button *{
    font-size:64px!important;line-height:1.05!important;
}
</style>
""")

st.page_link("streamlit_app.py", label="🏠 메인으로")
st.title("🔷 도형 선택하기")

reset_col, _ = st.columns([1, 4])
if reset_col.button("🔄 초기화", key="reset_button", use_container_width=True):
    st.session_state.shape_level = 1
    st.session_state.shape_streak = 0
    st.session_state.shape_problem = None
    st.session_state.shape_selected = None
    st.session_state.shape_feedback = ""
    st.session_state.shape_previous_signature = None
    st.session_state.shape_make_attempts = 0
    st.session_state.shape_stage = 0
    st.session_state.shape_advanced_level = 0
    st.rerun()

if "shape_level" not in st.session_state:
    st.session_state.shape_level = 1
if "shape_streak" not in st.session_state:
    st.session_state.shape_streak = 0
if "shape_problem" not in st.session_state:
    st.session_state.shape_problem = None
if "shape_selected" not in st.session_state:
    st.session_state.shape_selected = None
if "shape_feedback" not in st.session_state:
    st.session_state.shape_feedback = ""
if "shape_previous_signature" not in st.session_state:
    st.session_state.shape_previous_signature = None
if "shape_make_attempts" not in st.session_state:
    st.session_state.shape_make_attempts = 0
if "shape_stage" not in st.session_state:
    st.session_state.shape_stage = 0
if "shape_advanced_level" not in st.session_state:
    st.session_state.shape_advanced_level = 0

selected_shape = st.session_state.shape_selected
selected_shape_css = ""
if selected_shape is not None:
    selected_shape_css = f"""
    .st-key-shape_choice_{selected_shape} button,
    .st-key-shape_choice_{selected_shape} button * {{
        background:#111827!important;color:#fff!important;border-color:#111827!important;
    }}
    """
st.html(f"""
<style>
.st-key-reset_button button,.st-key-reset_button button *{{font-size:28px!important}}
.st-key-shape_choice_0 button,.st-key-shape_choice_0 button *,
.st-key-shape_choice_1 button,.st-key-shape_choice_1 button *,
.st-key-shape_choice_2 button,.st-key-shape_choice_2 button *,
.st-key-shape_choice_0 button,.st-key-shape_choice_0 button *,
.st-key-shape_choice_1 button,.st-key-shape_choice_1 button *,
.st-key-shape_choice_2 button,.st-key-shape_choice_2 button *,
.st-key-shape_choice_3 button,.st-key-shape_choice_3 button *,
.st-key-shape_answer button,.st-key-shape_answer button *,
.st-key-shape_next button,.st-key-shape_next button *{{font-size:64px!important;line-height:1.05!important}}
{selected_shape_css}
</style>
""")

RED = "#ef4444"
BLUE = "#2563eb"
PALETTES = [(RED,), (RED, BLUE)]


SHAPE_STAGES = ["시계 방향", "반시계 방향", "대칭", "분할", "색 다양화", "지금까지 내용 반복"]


def make_problem(level, stage=0):
    advanced_level = st.session_state.shape_advanced_level
    shape = "square"
    divisions = 4
    colors = [RED, BLUE]
    states = []

    if stage == 5:
        divisions = 4 if advanced_level == 0 else 6
        colors = [RED, BLUE, "#16a34a"]
        rule = "combined_advanced"
        states = []
        counts = [1, 2, 3, 4]
        start = random.randrange(divisions)
        direction = random.choice([1, -1])
        for i, count in enumerate(counts):
            indices = [(start + direction * j) % divisions for j in range(count)]
            state_colors = tuple(colors[j % len(colors)] for j in range(count))
            states.append((indices, state_colors))

    if stage == 0:
        rule = "clockwise"
        order = [0, 1, 3, 2]
        start = random.randrange(divisions)
        states = [([order[(start + i) % divisions]], (colors[0],)) for i in range(4)]
    elif stage == 1:
        rule = "counterclockwise"
        order = [0, 2, 3, 1]
        start = random.randrange(divisions)
        states = [([order[(start + i) % divisions]], (colors[0],)) for i in range(4)]
    elif stage == 2:
        rule = "symmetry"
        pairs = ([0, 3], [1, 2], [0, 3], [1, 2])
        states = [(pair, (colors[i % 2],)) for i, pair in enumerate(pairs)]
    elif stage == 3:
        rule = "division"
        states = [(list(range(i + 1)), (colors[0],)) for i in range(4)]
    elif stage == 4:
        rule = "color_variation"
        states = [([i], (colors[i % 2],)) for i in range(4)]

    blank = random.randrange(4)
    answer = states[blank]
    answer_signature = (tuple(answer[0]), tuple(answer[1]))

    if stage == 5:
        base_indices = list(answer[0])
        advanced_candidates = []
        if len(base_indices) > 1:
            advanced_candidates.append((base_indices[:-1], answer[1]))
        if len(base_indices) < divisions:
            advanced_candidates.append((base_indices + [len(base_indices)], answer[1]))
        advanced_candidates.append((
            base_indices,
            tuple(colors[(colors.index(color) + 1) % len(colors)] if color in colors else color for color in answer[1]),
        ))
        advanced_candidates.append(([(index + 1) % divisions for index in base_indices], answer[1]))

        distractors = []
        for indices, state_colors in advanced_candidates:
            candidate = (list(dict.fromkeys(indices)), tuple(state_colors))
            sig = (tuple(candidate[0]), tuple(candidate[1]))
            if sig != answer_signature and candidate not in distractors:
                distractors.append(candidate)
        candidates = [answer]
        for candidate in distractors:
            if len(candidates) == 4:
                break
            candidates.append(candidate)
        offset = 1
        while len(candidates) < 4:
            candidate = (
                [(index + offset) % divisions for index in base_indices],
                answer[1],
            )
            sig = (tuple(candidate[0]), tuple(candidate[1]))
            if sig != answer_signature and candidate not in candidates:
                candidates.append(candidate)
            offset += 1
            if offset > divisions:
                candidates.append((base_indices[:1], answer[1]))
                break
    else:
        candidates = [answer]
        reverse = ([((answer[0][0] - 1) % divisions)] if answer[0] else [], answer[1])
        shifted = ([((answer[0][0] + 1) % divisions)] if answer[0] else [], answer[1])
        if len(colors) > 1:
            swapped = (answer[0], tuple(colors[(colors.index(answer[1][0]) + 1) % len(colors)] for _ in answer[1]))
        else:
            swapped = (list(answer[0][:-1]) if len(answer[0]) > 1 else [answer[0][0]], answer[1])
        for candidate in [reverse, shifted, swapped]:
            sig = (tuple(candidate[0]), tuple(candidate[1]))
            if sig != answer_signature and candidate not in candidates:
                candidates.append(candidate)
        while len(candidates) < 4:
            fallback = ([random.randrange(divisions)], (random.choice(colors),))
            sig = (tuple(fallback[0]), tuple(fallback[1]))
            if sig != answer_signature and fallback not in candidates:
                candidates.append(fallback)
    candidates = candidates[:4]
    random.shuffle(candidates)

    problem = {
        "shape": shape,
        "divisions": divisions,
        "colors": colors,
        "states": states,
        "blank": blank,
        "answer": answer_signature,
        "candidates": candidates,
        "rule": rule,
    }
    signature = (
        shape,
        divisions,
        rule,
        tuple((tuple(state[0]), tuple(state[1])) for state in states),
        blank,
    )
    if signature == st.session_state.shape_previous_signature and st.session_state.shape_make_attempts < 20:
        st.session_state.shape_make_attempts += 1
        return make_problem(level, stage)
    st.session_state.shape_previous_signature = signature
    st.session_state.shape_make_attempts = 0
    return problem


def signature_svg(shape, divisions, state, size=190):
    indices = state[0]
    state_colors = state[1]
    color_for = {}
    for i, segment in enumerate(indices):
        color_for[segment] = state_colors[i % len(state_colors)] if state_colors else "#ffffff"

    if shape == "square":
        cols = 2 if divisions <= 4 else 3
        rows = (divisions + cols - 1) // cols
        cw = 240 / cols
        ch = 240 / rows
        rects = []
        for i in range(divisions):
            r, c = divmod(i, cols)
            rects.append(
                f'<rect x="{30+c*cw}" y="{30+r*ch}" width="{cw}" height="{ch}" '
                f'fill="{color_for.get(i, "#ffffff")}" stroke="#334155" stroke-width="3"/>'
            )
        svg = "".join(rects)
        return f'<svg width="{size}" height="{size}" viewBox="0 0 300 300" role="img">{svg}</svg>'

    if shape == "circle":
        paths = []
        cx = cy = 150
        radius = 120
        for i in range(divisions):
            a1 = i * 360 / divisions - 90
            a2 = (i + 1) * 360 / divisions - 90

            def point(angle):
                import math
                rad = math.radians(angle)
                return cx + radius * math.cos(rad), cy + radius * math.sin(rad)

            x1, y1 = point(a1)
            x2, y2 = point(a2)
            large = 1 if 360 / divisions > 180 else 0
            d = f"M {cx} {cy} L {x1:.2f} {y1:.2f} A {radius} {radius} 0 {large} 1 {x2:.2f} {y2:.2f} Z"
            paths.append(f'<path d="{d}" fill="{color_for.get(i, "#ffffff")}" stroke="#334155" stroke-width="3"/>')
        path_html = "".join(paths)
        return f'<svg width="{size}" height="{size}" viewBox="0 0 300 300" role="img">{path_html}</svg>'

    polygons = []
    top = (150, 25)
    bottom_left = (30, 275)
    bottom_right = (270, 275)
    for i in range(divisions):
        if i == divisions - 1:
            polygons.append(
                f'<polygon points="150,25 30,275 270,275" fill="{color_for.get(i, "#ffffff")}" stroke="#334155" stroke-width="3"/>'
            )
        else:
            x = 30 + i * 240 / divisions
            polygons.append(
                f'<polygon points="150,25 {x:.1f},275 {x+240/divisions:.1f},275" fill="{color_for.get(i, "#ffffff")}" stroke="#334155" stroke-width="3"/>'
            )
    polygon_html = "".join(polygons)
    return f'<svg width="{size}" height="{size}" viewBox="0 0 300 300" role="img">{polygon_html}</svg>'


if st.session_state.shape_problem is None:
    st.session_state.shape_problem = make_problem(st.session_state.shape_level, st.session_state.shape_stage)

p = st.session_state.shape_problem
st.markdown(f"**현재 단계: {st.session_state.shape_level}단계**　　⭐ 연속 정답: {st.session_state.shape_streak}개")
advanced_label = ""
if st.session_state.shape_stage == 5:
    advanced_divisions = 4 if st.session_state.shape_advanced_level == 0 else 6
    advanced_label = f" (난이도 {st.session_state.shape_advanced_level + 1}단계: 분할 {advanced_divisions}칸, 색 3가지)"
st.markdown(f"### 규칙 순서: {SHAPE_STAGES[st.session_state.shape_stage]}{advanced_label}")
st.markdown("도형들의 색칠 규칙을 보고 빈칸에 들어갈 도형을 선택해요.")

display_cols = st.columns(4)
for i, col in enumerate(display_cols):
    with col:
        if i == p["blank"]:
            st.markdown("<div style='height:163px;display:flex;align-items:center;justify-content:center;font-size:80px;color:#45748b;border:3px dashed #91aee8;border-radius:14px;background:white'>?</div>", unsafe_allow_html=True)
        else:
            st.markdown(signature_svg(p["shape"], p["divisions"], (p["states"][i][0], p["states"][i][1])), unsafe_allow_html=True)

st.markdown("### 빈칸에 들어갈 도형은?")
choice_cols = st.columns(4)
for i, candidate in enumerate(p["candidates"]):
    with choice_cols[i]:
        st.markdown(signature_svg(p["shape"], p["divisions"], candidate, 150), unsafe_allow_html=True)
        if st.button(f"{i+1}번 선택", key=f"shape_choice_{i}", use_container_width=True):
            st.session_state.shape_selected = i
            st.session_state.shape_feedback = ""
            st.rerun()

if st.session_state.shape_selected is not None:
    st.markdown(
        f"<div style='text-align:center;font-size:42px;font-weight:800;margin-top:12px'>"
        f"{st.session_state.shape_selected + 1}번 선택됨</div>",
        unsafe_allow_html=True,
    )

if st.button("✅ 정답 확인", key="shape_answer", use_container_width=True):
    if st.session_state.shape_selected is None:
        st.warning("먼저 도형을 선택해 주세요.")
    else:
        selected = p["candidates"][st.session_state.shape_selected]
        if (tuple(selected[0]), tuple(selected[1])) == p["answer"]:
            st.session_state.shape_streak += 1
            if st.session_state.shape_streak > 0 and st.session_state.shape_streak % 2 == 0:
                st.session_state.shape_level = min(6, st.session_state.shape_level + 1)
            st.session_state.shape_feedback = "correct"
            st.balloons()
        else:
            st.session_state.shape_feedback = "wrong"

if st.session_state.shape_feedback == "correct":
    completed = list(p["states"])
    completed[p["blank"]] = p["answer"]
    completed_html = "".join(
        f"<div style='display:inline-block;width:22%;text-align:center'>{signature_svg(p['shape'], p['divisions'], (completed[i][0], completed[i][1]), 150)}</div>"
        for i in range(4)
    )
    st.markdown(completed_html, unsafe_allow_html=True)
    if p["rule"] == "clockwise":
        if p["shape"] == "square" and p["divisions"] == 4:
            st.caption("사각형의 색칠된 면이 왼쪽 위 → 오른쪽 위 → 오른쪽 아래 → 왼쪽 아래 순서로 이동해요.")
        elif p["shape"] == "circle":
            st.caption("원에서 색칠된 면이 위쪽부터 시계 방향으로 한 조각씩 이동해요.")
        else:
            st.caption("사각형의 색칠된 면이 위쪽 왼쪽부터 오른쪽으로, 아래쪽은 오른쪽부터 왼쪽으로 이어지는 시계 방향 순서로 한 칸씩 이동해요.")
    elif p["rule"] == "increase":
        st.caption("색칠되는 면의 수가 하나씩 늘어요.")
    elif p["rule"] == "decrease":
        st.caption("색칠되는 면의 수가 하나씩 줄어요.")
    elif p["rule"] == "counterclockwise":
        st.caption("색칠된 면이 반시계 방향으로 한 칸씩 이동해요.")
    elif p["rule"] == "symmetry":
        st.caption("대칭이 되는 두 칸이 규칙적으로 색칠돼요.")
    elif p["rule"] == "division":
        st.caption("나누어진 칸의 수가 하나씩 늘어요.")
    elif p["rule"] == "color_variation":
        st.caption("칸의 위치와 색이 함께 다양하게 바뀌어요.")
    elif p["rule"] == "combined_advanced":
        st.caption("분할된 면과 다양한 색을 함께 이용한 규칙이 반복되며 난이도가 올라가요.")
    else:
        st.caption("색칠된 면은 시계 방향 순서로 이동하고, 위치와 색의 배열도 함께 바뀌어요.")
    if st.button("다음 문제 ➡️", key="shape_next", use_container_width=True):
        if st.session_state.shape_stage < len(SHAPE_STAGES) - 1:
            st.session_state.shape_stage += 1
        else:
            st.session_state.shape_advanced_level = min(st.session_state.shape_advanced_level + 1, 1)
        st.session_state.shape_problem = make_problem(st.session_state.shape_level, st.session_state.shape_stage)
        st.session_state.shape_selected = None
        st.session_state.shape_feedback = ""
        st.rerun()
elif st.session_state.shape_feedback == "wrong":
    st.markdown("<div class='hint-box'>💡 힌트: 색칠된 면이 시계 방향으로 어떻게 움직이거나 개수가 어떻게 변하는지 살펴보자!</div>", unsafe_allow_html=True)
