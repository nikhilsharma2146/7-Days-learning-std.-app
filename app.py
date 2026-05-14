import streamlit as st
import time
import random
import pandas as pd
from datetime import datetime

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="7Days AI Mastery",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- PREMIUM CYBERPUNK CSS ---
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&family=JetBrains+Mono:wght@400;700&display=swap');

    :root {
        --bg-color: #02040a;
        --neon-blue: #00d4ff;
        --neon-purple: #7c3aed;
        --neon-green: #00ff9f;
        --card-bg: rgba(255, 255, 255, 0.03);
        --text-main: #e2e8f0;
    }

    .stApp {
        background-color: var(--bg-color);
        color: var(--text-main);
        font-family: 'Outfit', sans-serif;
    }

    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background-color: #050816;
        border-right: 1px solid rgba(0, 212, 255, 0.1);
    }

    /* Neon Typography */
    .neon-glow {
        color: var(--neon-blue);
        text-shadow: 0 0 10px rgba(0, 212, 255, 0.8);
        font-weight: 800;
        letter-spacing: 1px;
    }

    /* Premium Cards */
    .premium-card {
        background: var(--card-bg);
        backdrop-filter: blur(12px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 20px;
        padding: 24px;
        margin-bottom: 20px;
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    }

    .premium-card:hover {
        border-color: var(--neon-blue);
        transform: translateY(-5px);
        box-shadow: 0 10px 30px rgba(0, 212, 255, 0.1);
    }

    /* Progress System */
    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, var(--neon-blue), var(--neon-purple));
    }

    /* Custom Buttons */
    .stButton>button {
        width: 100%;
        background: linear-gradient(135deg, var(--neon-blue), var(--neon-purple));
        color: white;
        border: none;
        border-radius: 12px;
        padding: 12px;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 1px;
        transition: all 0.3s ease;
    }

    .stButton>button:hover {
        box-shadow: 0 0 20px rgba(0, 212, 255, 0.5);
        transform: scale(1.02);
    }

    /* Chat Bubbles */
    .chat-bubble {
        padding: 15px;
        border-radius: 15px;
        margin-bottom: 10px;
        border: 1px solid rgba(255,255,255,0.1);
    }
    .user-bubble { background: rgba(124, 58, 237, 0.15); border-color: var(--neon-purple); }
    .ai-bubble { background: rgba(0, 212, 255, 0.05); border-color: var(--neon-blue); }

    h1, h2, h3 { font-family: 'JetBrains Mono', monospace; }
    </style>
""", unsafe_allow_html=True)

# --- INITIAL STATE ---
if 'xp' not in st.session_state:
    st.session_state.xp = 2450
if 'level' not in st.session_state:
    st.session_state.level = 4
if 'streak' not in st.session_state:
    st.session_state.streak = 5
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []

# --- SIDEBAR ---
with st.sidebar:
    st.markdown("<h1 class='neon-glow'>7DAYS.AI</h1>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:0.8rem; color:#8892b0'>GEN-AI MASTERY PLATFORM</p>", unsafe_allow_html=True)
    st.markdown("---")
    
    menu = st.radio(
        "MISSION CONTROL",
        ["Dashboard", "Learning Roadmap", "AI Neural Mentor", "Leaderboard", "Certificate"],
        index=0
    )
    
    st.markdown("---")
    st.markdown("### OPERATOR STATUS")
    col_a, col_b = st.columns(2)
    col_a.metric("LEVEL", st.session_state.level)
    col_b.metric("STREAK", f"{st.session_state.streak}🔥")
    
    xp_target = 3500
    progress = min(st.session_state.xp / xp_target, 1.0)
    st.progress(progress)
    st.caption(f"XP: {st.session_state.xp} / {xp_target}")

# --- DASHBOARD ---
if menu == "Dashboard":
    st.markdown("<h1 class='neon-glow'>NEURAL INTERFACE</h1>", unsafe_allow_html=True)
    st.write("System online. Curriculum synchronization at 65%.")
    
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(f"""
            <div class='premium-card'>
                <h4 style='color:#00d4ff; margin:0'>XP POINTS</h4>
                <h1 style='margin:10px 0'>{st.session_state.xp}</h1>
                <p style='color:#8892b0; font-size:0.8rem'>+150 Today</p>
            </div>
        """, unsafe_allow_html=True)
    with c2:
        st.markdown(f"""
            <div class='premium-card'>
                <h4 style='color:#7c3aed; margin:0'>MODULES</h4>
                <h1 style='margin:10px 0'>12 / 21</h1>
                <p style='color:#8892b0; font-size:0.8rem'>Day 5 Unlocked</p>
            </div>
        """, unsafe_allow_html=True)
    with c3:
        st.markdown(f"""
            <div class='premium-card'>
                <h4 style='color:#00ff9f; margin:0'>GLOBAL RANK</h4>
                <h1 style='margin:10px 0'>#42</h1>
                <p style='color:#8892b0; font-size:0.8rem'>Top 5% Elite</p>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("### UPCOMING MODULE: DAY 5")
    st.markdown("""
        <div class='premium-card' style='border-left: 5px solid #00d4ff'>
            <h3 style='margin:0'>Contextual Engineering & Fine-Tuning</h3>
            <p>Master the art of teaching LLMs your specific domain knowledge through advanced context management.</p>
            <div style='display:flex; gap:10px'>
                <span class='xp-badge' style='background:rgba(0,212,255,0.1); color:#00d4ff; padding:2px 10px; border-radius:10px'>VIDEO: 12min</span>
                <span class='xp-badge' style='background:rgba(124,58,237,0.1); color:#7c3aed; padding:2px 10px; border-radius:10px'>LAB: 45min</span>
            </div>
        </div>
    """, unsafe_allow_html=True)
    if st.button("LAUNCH DAY 5 MODULE"):
        st.toast("Module initialized. Connecting to Neural Bridge...")

# --- ROADMAP ---
elif menu == "Learning Roadmap":
    st.markdown("<h1 class='neon-glow'>AI MASTERY PATHWAY</h1>", unsafe_allow_html=True)
    
    days = [
        ("Day 1", "Foundations: LLM Architecture", "Completed"),
        ("Day 2", "Prompt Engineering: Zero to Hero", "Completed"),
        ("Day 3", "Chain of Thought & Logic Chains", "Completed"),
        ("Day 4", "Advanced Context Window Management", "In Progress"),
        ("Day 5", "RAG & Custom Knowledge Bases", "Locked"),
        ("Day 6", "Autonomous AI Agents", "Locked"),
        ("Day 7", "Capstone: Building Your AI MVP", "Locked"),
    ]
    
    for day, title, status in days:
        with st.expander(f"{day}: {title} | {status}"):
            st.write(f"Deep dive into {title}. Mastering these concepts is critical for Gen-AI excellence.")
            if status == "Completed":
                st.markdown("<p style='color:#00ff9f'>✅ MISSION SUCCESSFUL</p>", unsafe_allow_html=True)
            elif status == "In Progress":
                st.markdown("<p style='color:#00d4ff'>⚡ ACTIVE MISSION</p>", unsafe_allow_html=True)
                st.button(f"CONTINUE {day}", key=day)
            else:
                st.markdown("<p style='color:#8892b0'>🔒 ENCRYPTED (Finish previous modules)</p>", unsafe_allow_html=True)

# --- CHAT ---
elif menu == "AI Neural Mentor":
    st.markdown("<h1 class='neon-glow'>NEURAL MENTOR</h1>", unsafe_allow_html=True)
    st.write("Direct uplink to GPT-4o optimized for 7Days curriculum.")
    
    for msg in st.session_state.chat_history:
        role_class = "user-bubble" if msg["role"] == "user" else "ai-bubble"
        st.markdown(f"<div class='chat-bubble {role_class}'>{msg['content']}</div>", unsafe_allow_html=True)

    if prompt := st.chat_input("Query the Neural Network..."):
        st.session_state.chat_history.append({"role": "user", "content": prompt})
        with st.spinner("Processing Neural Query..."):
            time.sleep(1) # Simulate AI thinking
            responses = [
                "In Gen-AI, context is everything. Day 5 will teach you how to expand your model's knowledge.",
                "Few-shot prompting is powerful, but Chain-of-Thought is what gives models 'reasoning' capabilities.",
                "The current streak you have (5 days) is statistically significant for habit formation in learning complex tech.",
                "To optimize your prompt, focus on Persona, Task, and Constraints. We call this the PTC framework."
            ]
            response = random.choice(responses)
            st.session_state.chat_history.append({"role": "assistant", "content": response})
            st.rerun()

# --- LEADERBOARD ---
elif menu == "Leaderboard":
    st.markdown("<h1 class='neon-glow'>TOP OPERATORS</h1>", unsafe_allow_html=True)
    
    df = pd.DataFrame([
        {"RANK": 1, "OPERATOR": "Cipher_Master", "XP": 15400, "STREAK": 28},
        {"RANK": 2, "OPERATOR": "Neo_AI", "XP": 14200, "STREAK": 21},
        {"RANK": 3, "OPERATOR": "Prompt_King", "XP": 13850, "STREAK": 19},
        {"RANK": 4, "OPERATOR": "You", "XP": st.session_state.xp, "STREAK": st.session_state.streak},
    ])
    
    st.dataframe(df, hide_index=True, use_container_width=True)
    st.success("You are in the Top 5% of global learners!")

# --- CERTIFICATE ---
elif menu == "Certificate":
    st.markdown("<h1 class='neon-glow'>MASTERY CERTIFICATE</h1>", unsafe_allow_html=True)
    
    st.write("Current Status: **65% Completion**")
    st.progress(0.65)
    
    st.markdown("""
        <div style='border: 2px dashed rgba(255,255,255,0.1); padding: 60px; text-align: center; border-radius: 30px; margin-top: 20px; background: rgba(255,255,255,0.01)'>
            <h2 style='color: rgba(255,255,255,0.2)'>LOCKED</h2>
            <p style='color: #8892b0'>Complete the 7-Day Curriculum to unlock your NFT-verified certificate.</p>
        </div>
    """, unsafe_allow_html=True)

# --- FOOTER ---
st.markdown("---")
st.markdown("<p style='text-align: center; color: #8892b0; font-size: 0.8rem'>7DAYS.AI | SECURE NEURAL UPLINK | v2.0.4</p>", unsafe_allow_html=True)
