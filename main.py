import base64
import json
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from ai_engine import generate_outfit

BASE_DIR = Path(__file__).resolve().parent

JS_MODULES = [
    "data.js",
    "theme.js",
    "camera.js",
    "favorites.js",
    "products.js",
    "recommendations.js",
    "gallery.js",
    "chatbot.js",
    "app.js",
]

app = FastAPI(title="Styliosenz.ai")


class UserInput(BaseModel):
    occasion: str
    color: str
    style: str


@app.post("/recommend-style")
def recommend(data: UserInput):
    result = generate_outfit(data.occasion, data.color, data.style)
    return {"recommendation": result}


def _to_data_url(source: str) -> str:
    encoded = base64.b64encode(source.encode("utf-8")).decode("ascii")
    return f"data:text/javascript;base64,{encoded}"


def build_standalone_html() -> str:
    """Inline CSS and rewrite ES module imports into an importmap for embedded rendering."""
    html = (BASE_DIR / "index.html").read_text(encoding="utf-8")

    for css_file in ("main.css", "components.css", "responsive.css"):
        css_text = (BASE_DIR / css_file).read_text(encoding="utf-8")
        html = html.replace(
            f'<link rel="stylesheet" href="{css_file}">',
            f"<style>\n{css_text}\n</style>",
        )

    import_map = {}
    for mod in JS_MODULES:
        js_text = (BASE_DIR / mod).read_text(encoding="utf-8")
        for target in JS_MODULES:
            js_text = js_text.replace(f"'./{target}'", f"'sz/{target}'")
            js_text = js_text.replace(f'"./{target}"', f'"sz/{target}"')
        import_map[f"sz/{mod}"] = _to_data_url(js_text)

    map_tag = f'<script type="importmap">{json.dumps({"imports": import_map})}</script>'
    html = html.replace("</head>", f"  {map_tag}\n</head>")
    html = html.replace(
        '<script type="module" src="app.js"></script>',
        '<script type="module">import "sz/app.js";</script>',
    )
    return html


# Mount static files from project root for FastAPI/Uvicorn usage
app.mount("/", StaticFiles(directory=str(BASE_DIR), html=True), name="frontend")


# Render the full Styliosenz.ai web experience when launched via Streamlit
try:
    import streamlit as st
    import streamlit.components.v1 as components
    from streamlit import runtime

    if runtime.exists():
        st.set_page_config(
            page_title="Styliosenz.ai — AI Fashion Stylist",
            page_icon="✨",
            layout="wide",
            initial_sidebar_state="collapsed",
        )
        st.markdown(
            """
            <style>
              header[data-testid="stHeader"] { display: none; }
              .block-container { padding: 0 !important; max-width: 100% !important; }
              iframe { width: 100% !important; height: 100vh !important; border: none !important; display: block; }
            </style>
            """,
            unsafe_allow_html=True,
        )
        components.html(build_standalone_html(), height=900, scrolling=True)
except ImportError:
    pass
