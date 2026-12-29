from pathlib import Path
import streamlit as st

from importlib.util import spec_from_file_location, module_from_spec

spec = spec_from_file_location("text_reader", Path("Day 1/Text_Reader.py"))
mod = module_from_spec(spec)
spec.loader.exec_module(mod)

st.title("Day 1 — UTF-8 Text Reader")
path_input = st.text_input("File path", value="Day 1/sample.txt")

try:
    content = mod.read_text_file(path_input)
    st.caption(f"Loaded {len(content)} characters")
    st.text_area("Contents", value=content, height=220)
except Exception as exc:
    st.error(str(exc))