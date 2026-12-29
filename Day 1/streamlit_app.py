from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import tempfile

import streamlit as st

BASE_DIR = Path(__file__).resolve().parent
reader_path = BASE_DIR / "Text_Reader.py"

spec = spec_from_file_location("text_reader", reader_path)
mod = module_from_spec(spec)
spec.loader.exec_module(mod)

st.title("Day 1 — UTF-8 Text Reader")
st.write("Upload a `.txt` file to read it dynamically, or inspect the default sample.")

uploaded_file = st.file_uploader("Choose a .txt file", type=["txt"])

try:
    if uploaded_file is not None:
        suffix = Path(uploaded_file.name).suffix or ".txt"
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
            tmp.write(uploaded_file.getvalue())
            tmp_path = Path(tmp.name)

        try:
            content = mod.read_text_file(tmp_path)
        finally:
            tmp_path.unlink(missing_ok=True)

        source_label = uploaded_file.name
    else:
        default_path = BASE_DIR / "sample.txt"
        content = mod.read_text_file(default_path)
        source_label = "Day 1/sample.txt (default)"

    st.caption(f"Source: {source_label} · Loaded {len(content)} characters")
    st.text_area("Contents", value=content, height=240)
except Exception as exc:
    st.error(str(exc))