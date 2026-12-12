import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))
    
import streamlit as st
from pydantic import ValidationError
from app.generator import generate_description
from app.schemas import ProductInput

st.set_page_config(
    page_title="Forma — Product Description Studio",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------- Visual system ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');

:root {
  --ink: #18262d;
  --muted: #68777d;
  --paper: #f5f7f5;
  --card: #ffffff;
  --line: #e3eae6;
  --teal: #087e78;
  --teal-dark: #075d59;
  --mint: #e8f4ef;
}
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.stApp { background: var(--paper); color: var(--ink); }
header[data-testid="stHeader"] { background: rgba(245,247,245,.88); }
.block-container { max-width: 1240px; padding-top: 2.0rem; padding-bottom: 3rem; }
[data-testid="stSidebar"] { background: #132c31; border-right: 1px solid #254248; }
[data-testid="stSidebar"] * { color: #edf6f2 !important; }
[data-testid="stSidebar"] .stCaption { color: #b8cbc6 !important; }
[data-testid="stSidebar"] [data-testid="stRadio"] label { color: #edf6f2 !important; }
[data-testid="stSidebar"] input { background: #1d3b40 !important; color: white !important; }
.brand-row { display:flex; align-items:center; gap:12px; margin-bottom: 1.2rem; }
.brand-mark {
  width:42px;height:42px;border-radius:14px;display:flex;align-items:center;
  justify-content:center;background:#087e78;color:white;font-size:23px;font-weight:800;
  box-shadow:0 8px 20px rgba(8,126,120,.20);
}
.brand-name { font:800 19px 'Manrope',sans-serif; letter-spacing:-.5px; color:#183139; }
.brand-sub { color:#82918d; font-size:11px; letter-spacing:1.7px; text-transform:uppercase; }
.hero {
  background: linear-gradient(115deg,#15363a 0%,#1c5552 62%,#287d72 100%);
  color:white; border-radius:24px; padding:32px 36px; margin: 8px 0 25px;
  position:relative; overflow:hidden; box-shadow:0 16px 40px rgba(19,54,58,.13);
}
.hero:after {
  content:"✦"; position:absolute; right:55px; top:-38px; font-size:190px;
  color:rgba(255,255,255,.07); transform:rotate(12deg);
}
.hero-kicker { color:#a9d8ca; font-size:11px; font-weight:700; letter-spacing:2px; text-transform:uppercase; }
.hero h1 { color:white; font:800 34px 'Manrope',sans-serif; letter-spacing:-1.2px; margin:8px 0 8px; }
.hero p { color:#d5e9e3; font-size:14px; max-width:680px; margin:0; line-height:1.65; }
.hero-pill { display:inline-block; margin-top:17px; border:1px solid rgba(255,255,255,.25);
  background:rgba(255,255,255,.10); padding:6px 11px; border-radius:99px; font-size:11px; color:#effaf5; }
.section-label { color:#087e78; font-size:11px; font-weight:800; letter-spacing:1.7px; text-transform:uppercase; margin: 6px 0 7px; }
.section-title { font:800 21px 'Manrope',sans-serif; color:#1a3035; margin:0 0 4px; letter-spacing:-.5px; }
.section-help { color:#7a8985; font-size:13px; margin-bottom:17px; }
.panel {
  background:white; border:1px solid var(--line); border-radius:18px;
  padding:23px 25px; box-shadow:0 5px 18px rgba(25,55,48,.035);
}
.metric {
  background:#fff;border:1px solid var(--line);border-radius:15px;padding:14px 17px;
}
.metric-label { color:#83908c;font-size:10px;font-weight:700;letter-spacing:1.2px;text-transform:uppercase; }
.metric-value { color:#1b3c3d;font:800 18px 'Manrope',sans-serif;margin-top:4px; }
div[data-testid="stTextInput"] label, div[data-testid="stTextArea"] label,
div[data-testid="stSelectbox"] label { color:#31474a !important; font-weight:600 !important; font-size:12px !important; }
div[data-testid="stTextInput"] input, div[data-testid="stTextArea"] textarea {
  background:#fbfcfb !important; border:1px solid #dce6e1 !important;
  border-radius:10px !important; color:#213438 !important;
}
div[data-testid="stTextInput"] input:focus, div[data-testid="stTextArea"] textarea:focus {
  border-color:#0a9388 !important; box-shadow:0 0 0 1px #0a9388 !important;
}
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
  background:#fbfcfb !important; border-color:#dce6e1 !important; border-radius:10px !important;
}
.stButton > button, .stFormSubmitButton > button, div[data-testid="stDownloadButton"] button {
  border-radius:10px !important; border:0 !important; background:#087e78 !important;
  color:white !important; font-weight:700 !important; padding: .62rem 1.1rem !important;
  box-shadow:0 6px 15px rgba(8,126,120,.15);
}
.stButton > button:hover, .stFormSubmitButton > button:hover { background:#075d59 !important; }
.result-card {
  background:linear-gradient(145deg,#ffffff,#f7fbf8);border:1px solid #dce9e2;
  border-radius:18px;padding:24px 26px;margin:10px 0 16px;
}
.result-kicker { color:#087e78;font-size:10px;font-weight:800;letter-spacing:1.6px;text-transform:uppercase; }
.result-heading { color:#19383a;font:800 24px 'Manrope',sans-serif;margin:7px 0 10px; }
.result-copy { color:#42565a;font-size:15px;line-height:1.8; }
.feature-chip { display:inline-block;background:#e9f4ef;color:#17645b;border:1px solid #d5e9df;
  border-radius:8px;padding:7px 10px;margin:4px 5px 4px 0;font-size:12px;font-weight:600; }
.note-box { background:#f3f8f5;border:1px solid #dcebe2;border-radius:12px;padding:13px 15px;color:#52655f;font-size:13px; }
.footer { border-top:1px solid #e2e9e5;margin-top:34px;padding-top:15px;color:#91a09a;font-size:11px; }
div[data-testid="stAlert"] { border-radius:12px; }

/* Fix placeholder visibility */
div[data-testid="stTextInput"] input::placeholder,
div[data-testid="stTextArea"] textarea::placeholder {
    color: #788783 !important;
    opacity: 1 !important;
    -webkit-text-fill-color: #788783 !important;
}

/* Make typed text darker */
div[data-testid="stTextInput"] input,
div[data-testid="stTextArea"] textarea {
    color: #243b3b !important;
    -webkit-text-fill-color: #243b3b !important;
}

/* Improve input background */
div[data-testid="stTextInput"] input,
div[data-testid="stTextArea"] textarea {
    background-color: #ffffff !important;
}

</style>
""", unsafe_allow_html=True)

# ---------- Sidebar ----------
with st.sidebar:
    st.markdown("""
    <div style="padding:10px 2px 22px">
      <div style="display:flex;align-items:center;gap:11px">
        <div style="width:38px;height:38px;background:#0b9388;border-radius:12px;display:flex;align-items:center;justify-content:center;font-size:21px">✦</div>
        <div><div style="font:800 17px Manrope;color:#fff">FORMA</div>
        <div style="font-size:9px;letter-spacing:1.7px;color:#9bbab2">CONTENT STUDIO</div></div>
      </div>
    </div>
    <div style="height:1px;background:#29464a;margin-bottom:20px"></div>
    """, unsafe_allow_html=True)
    st.markdown("#### Workspace settings")
    provider_label = st.radio(
        "Generation engine",
        ["Offline demo", "Local Ollama AI"],
        help="Offline demo uses a deterministic template. Ollama mode uses a local language model."
    )
    model = st.text_input("Model name", value="llama3.2")
    st.markdown(
        f'<div style="background:#1d3d40;border:1px solid #31565a;border-radius:10px;padding:11px 12px;margin-top:12px">'
        f'<div style="font-size:9px;letter-spacing:1.3px;color:#9bbab2">PROMPT VERSION</div>'
        f'<div style="font-size:14px;font-weight:700;color:#fff;margin-top:4px">v1.0.0</div></div>',
        unsafe_allow_html=True
    )
    st.markdown("<div style='height:22px'></div>", unsafe_allow_html=True)
    st.caption("A focused workspace for grounded, attribute-led product copy.")
    st.markdown("<div style='height:20px'></div><div style='font-size:10px;color:#83a49c'>PROTOTYPE • NO COMPANY INTEGRATION</div>", unsafe_allow_html=True)

# ---------- Header ----------
st.markdown("""
<div class="brand-row">
  <div class="brand-mark">✦</div>
  <div><div class="brand-name">Forma Studio</div><div class="brand-sub">Generative content workspace</div></div>
</div>
<div class="hero">
  <div class="hero-kicker">AI-powered product storytelling</div>
  <h1>Words that make products<br>stand out.</h1>
  <p>Turn product attributes into clear, compelling descriptions. Forma keeps the copy grounded in the information you provide—and makes missing details visible instead of guessing.</p>
  <span class="hero-pill">✦ &nbsp; Prompt-led generation &nbsp; • &nbsp; Structured output &nbsp; • &nbsp; Built-in checks</span>
</div>
""", unsafe_allow_html=True)

m1, m2, m3 = st.columns(3)
with m1:
    st.markdown('<div class="metric"><div class="metric-label">WORKFLOW</div><div class="metric-value">Attribute → Copy</div></div>', unsafe_allow_html=True)
with m2:
    st.markdown('<div class="metric"><div class="metric-label">OUTPUT</div><div class="metric-value">Structured JSON</div></div>', unsafe_allow_html=True)
with m3:
    st.markdown('<div class="metric"><div class="metric-label">SAFETY</div><div class="metric-value">Grounded claims</div></div>', unsafe_allow_html=True)

st.markdown("<div style='height:25px'></div>", unsafe_allow_html=True)
left, right = st.columns([1.15, .85], gap="large")

with left:
    st.markdown('<div class="section-label">01 / Product details</div><div class="section-title">Tell us about your product</div><div class="section-help">Add the facts you want the description to be based on. Required fields are marked with *.</div>', unsafe_allow_html=True)
    with st.container(border=True):
        with st.form("product_form", clear_on_submit=False):
            product_name = st.text_input("Product name *", placeholder="e.g. Everyday Backpack")
            category = st.text_input("Category *", placeholder="e.g. Bags & accessories")
            features = st.text_area("Key features *", placeholder="Separate features with commas. e.g. Two compartments, padded shoulder straps, front zip pocket", height=115)
            c1, c2 = st.columns(2)
            with c1:
                material = st.text_input("Material", placeholder="e.g. Recycled polyester")
            with c2:
                dimensions = st.text_input("Dimensions", placeholder="e.g. 45 × 30 × 15 cm")
            intended_use = st.text_input("Intended use", placeholder="e.g. Daily commute, college")
            tone = st.selectbox("Writing style", ["Professional", "Friendly", "Minimal", "Persuasive"])
            submitted = st.form_submit_button("✦  Generate description", use_container_width=True, type="primary")

with right:
    st.markdown('<div class="section-label">02 / Output preview</div><div class="section-title">Your description</div><div class="section-help">Your generated copy and quality notes will appear here.</div>', unsafe_allow_html=True)
    if not submitted:
        st.markdown("""
        <div class="panel" style="min-height:360px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center">
          <div style="width:62px;height:62px;border-radius:20px;background:#e9f4ef;display:flex;align-items:center;justify-content:center;font-size:28px;color:#087e78;margin-bottom:16px">✧</div>
          <div style="font:800 17px Manrope;color:#244044">Ready when you are</div>
          <div style="font-size:13px;color:#879590;max-width:260px;line-height:1.6;margin-top:7px">Complete the product details and generate your first description.</div>
        </div>
        """, unsafe_allow_html=True)
    else:
        data = {
            "product_name": product_name.strip(), "category": category.strip(),
            "features": features.strip(), "material": material.strip(),
            "dimensions": dimensions.strip(), "intended_use": intended_use.strip(),
            "tone": tone
        }
        try:
            validated_input = ProductInput.model_validate(data)
            with st.spinner("Crafting your product copy..."):
                result = generate_description(
                    validated_input.model_dump(),
                    provider="ollama" if provider_label == "Local Ollama AI" else "offline",
                    model=model
                )
            st.success("Description generated and validated.")
            st.markdown(
                f'<div class="result-card"><div class="result-kicker">Product description</div>'
                f'<div class="result-heading">{result.product_name}</div>'
                f'<div class="result-copy">{result.short_description}</div></div>',
                unsafe_allow_html=True
            )
            st.markdown("**Key features**")
            chips = "".join(f'<span class="feature-chip">{item}</span>' for item in result.key_features)
            st.markdown(chips or "_No features returned._", unsafe_allow_html=True)
            st.markdown("<div style='height:15px'></div>**Quality & uncertainty**", unsafe_allow_html=True)
            missing = ", ".join(result.missing_information) or "No missing optional details identified."
            st.markdown(f'<div class="note-box"><b>Missing information</b><br>{missing}<br><br><b>Claims not made</b><br>{" ".join(result.claims_not_made)}</div>', unsafe_allow_html=True)
            st.download_button(
                "↓  Download structured JSON",
                data=result.model_dump_json(indent=2),
                file_name="product_description.json",
                mime="application/json",
                use_container_width=True
            )
        except ValidationError as exc:
            st.error("A few details need your attention. Please check the required fields.")
            for error in exc.errors():
                st.write(f"• **{error['loc'][0]}:** {error['msg']}")
        except Exception as exc:
            st.error(f"Generation or validation failed: {exc}")
            if provider_label == "Local Ollama AI":
                st.info("Check that Ollama is running and the selected model is installed. See README for setup.")

st.markdown("""
<div class="footer">FORMA STUDIO &nbsp;•&nbsp; GENERATIVE AI PRODUCT DESCRIPTION WRITER
<span style="float:right">Prototype v1.0.0 &nbsp; | &nbsp; Local-first demo</span></div>
""", unsafe_allow_html=True)
