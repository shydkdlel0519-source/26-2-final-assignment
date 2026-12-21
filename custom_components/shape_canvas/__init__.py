from pathlib import Path
import streamlit.components.v1 as components

_component = components.declare_component(
    "shape_canvas",
    path=str(Path(__file__).parent / "frontend"),
)


def shape_canvas(shape="square", divisions=4, colors=None, selected=0, editor=False, key=None):
    return _component(
        shape=shape,
        divisions=divisions,
        colors=colors or [],
        selected=selected,
        editor=editor,
        default={"segments": [], "action": None},
        key=key,
    )
