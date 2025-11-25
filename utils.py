
import streamlit as st

def header(title, subtitle=None):
    st.markdown(f"""
    <div style='padding:10px 16px; border-radius:12px; background:linear-gradient(90deg,#4f46e5,#06b6d4); color:white'>
      <h1 style='margin:0'>{title}</h1>
      {f"<p style='margin:4px 0 0 0; opacity:0.95'>{subtitle}</p>" if subtitle else ""}
    </div>
    """, unsafe_allow_html=True)

def info_card(title, body):
    st.markdown(f"""
    <div style='padding:12px; border-radius:10px; box-shadow: 0 6px 18px rgba(0,0,0,0.06); background:white'>
      <h3 style='margin:0'>{title}</h3>
      <div style='color:#475569'>{body}</div>
    </div>
    """, unsafe_allow_html=True)
