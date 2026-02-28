import streamlit as st
import streamlit.components.v1 as components
import os
import http.server
import socketserver
import threading
import time
import functools

# Configuration
# For Hugging Face, we use a port that is unlikely to conflict
PORT = 7860 
DIST_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "dist"))

def start_server():
    if not os.path.exists(DIST_DIR):
        return
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=DIST_DIR)
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("0.0.0.0", PORT), handler) as httpd:
        httpd.serve_forever()

if 'server_started' not in st.session_state:
    if os.path.exists(DIST_DIR):
        thread = threading.Thread(target=start_server, daemon=True)
        thread.start()
        st.session_state['server_started'] = True
        time.sleep(2)

st.set_page_config(page_title="Social Gravity", page_icon="🌌", layout="wide")

st.markdown("""
    <style>
        #MainMenu {visibility: hidden;}
        header {visibility: hidden;}
        footer {visibility: hidden;}
        .stApp { margin: 0; padding: 0; background-color: #020617; }
        iframe { border: none; width: 100%; height: 100vh; }
    </style>
""", unsafe_allow_html=True)

# On Hugging Face, we can use the relative path or the internal IP
components.iframe(f"http://0.0.0.0:{PORT}", height=1000, scrolling=True)
