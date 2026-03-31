# frontend/app.py
# AI Digital Twin — Streamlit Dashboard

import streamlit as st
import requests
import json
from datetime import datetime

# ─────────────────────────────────────────
# Config
# ─────────────────────────────────────────
API_URL = "http://localhost:8000"

st.set_page_config(
    page_title="AI Digital Twin",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─────────────────────────────────────────
# Custom CSS — Dark, futuristic, premium
# ─────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

* { font-family: 'Space Grotesk', sans-serif; }
code, .mono { font-family: 'JetBrains Mono', monospace; }

/* Background */
.stApp {
    background: #080b14;
    color: #e2e8f0;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #0d1117 !important;
    border-right: 1px solid #1e2d3d;
}

/* Headings */
h1 { color: #00d4ff !important; letter-spacing: -0.5px; }
h2, h3 { color: #94d1ff !important; }
label { color: #8899aa !important; font-size: 0.85rem !important; letter-spacing: 0.05em !important; text-transform: uppercase !important; }

/* Text areas & inputs */
textarea, input {
    background: #0d1117 !important;
    border: 1px solid #1e2d3d !important;
    border-radius: 8px !important;
    color: #e2e8f0 !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.88rem !important;
}
textarea:focus, input:focus {
    border-color: #00d4ff !important;
    box-shadow: 0 0 0 2px rgba(0, 212, 255, 0.15) !important;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(135deg, #00d4ff, #0066ff) !important;
    color: #000 !important;
    font-weight: 700 !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 0.65rem 2rem !important;
    letter-spacing: 0.05em !important;
    transition: all 0.2s ease !important;
}
.stButton > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 20px rgba(0, 212, 255, 0.35) !important;
}

/* Cards */
.twin-card {
    background: #0d1117;
    border: 1px solid #1e2d3d;
    border-radius: 12px;
    padding: 1.2rem 1.5rem;
    margin-bottom: 1rem;
}
.twin-card:hover { border-color: #00d4ff44; transition: border-color 0.3s ease; }

/* Priority badge */
.badge-high { background: #ff4444; color: white; padding: 3px 12px; border-radius: 20px; font-size: 0.78rem; font-weight: 700; }
.badge-medium { background: #ff9900; color: black; padding: 3px 12px; border-radius: 20px; font-size: 0.78rem; font-weight: 700; }
.badge-low { background: #00cc66; color: black; padding: 3px 12px; border-radius: 20px; font-size: 0.78rem; font-weight: 700; }

/* Action step */
.action-step {
    background: #111827;
    border-left: 3px solid #00d4ff;
    border-radius: 0 8px 8px 0;
    padding: 0.8rem 1rem;
    margin-bottom: 0.6rem;
}
.step-num {
    color: #00d4ff;
    font-weight: 700;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.8rem;
}
.step-why { color: #5577aa; font-size: 0.82rem; margin-top: 0.2rem; }
.step-time { color: #00d4ff88; font-size: 0.78rem; font-family: 'JetBrains Mono', monospace; }

/* Insight pill */
.insight-pill {
    display: inline-block;
    background: #111827;
    border: 1px solid #1e2d3d;
    border-radius: 20px;
    padding: 4px 14px;
    margin: 3px;
    font-size: 0.82rem;
    color: #94d1ff;
}

/* Risk item */
.risk-item {
    background: #1a0a0a;
    border: 1px solid #ff444433;
    border-radius: 8px;
    padding: 0.6rem 1rem;
    margin-bottom: 0.4rem;
    color: #ff8888;
    font-size: 0.85rem;
}

/* Pattern item */
.pattern-item {
    background: #0a1a0f;
    border: 1px solid #00cc6633;
    border-radius: 8px;
    padding: 0.6rem 1rem;
    margin-bottom: 0.4rem;
    color: #88ffbb;
    font-size: 0.85rem;
}

/* Twin reasoning box */
.reasoning-box {
    background: #050d1f;
    border: 1px solid #00d4ff33;
    border-radius: 10px;
    padding: 1rem 1.2rem;
    color: #94b8d0;
    font-size: 0.88rem;
    line-height: 1.7;
    font-style: italic;
}

/* Metric */
.metric-box {
    background: #0d1117;
    border: 1px solid #1e2d3d;
    border-radius: 10px;
    padding: 1rem;
    text-align: center;
}
.metric-value { font-size: 1.8rem; font-weight: 700; color: #00d4ff; }
.metric-label { font-size: 0.75rem; color: #5577aa; text-transform: uppercase; letter-spacing: 0.08em; }

/* Divider */
hr { border-color: #1e2d3d !important; }

/* Tabs */
.stTabs [data-baseweb="tab-list"] { gap: 4px; background: #0d1117; border-radius: 8px; padding: 4px; }
.stTabs [data-baseweb="tab"] { background: transparent; color: #5577aa; border-radius: 6px; }
.stTabs [aria-selected="true"] { background: #1e2d3d !important; color: #00d4ff !important; }

/* Scrollbar */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: #080b14; }
::-webkit-scrollbar-thumb { background: #1e2d3d; border-radius: 3px; }
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────
# Helpers
# ─────────────────────────────────────────

def check_api():
    try:
        r = requests.get(f"{API_URL}/health", timeout=3)
        return r.status_code == 200
    except:
        return False


def call_analyze(email, notes, tasks, user_name):
    try:
        r = requests.post(f"{API_URL}/analyze", json={
            "email": email, "notes": notes, "tasks": tasks, "user_name": user_name
        }, timeout=60)
        return r.json()
    except Exception as e:
        return {"success": False, "error": str(e)}


def get_memory():
    try:
        r = requests.get(f"{API_URL}/memory", timeout=5)
        return r.json()
    except:
        return {}


def clear_memory():
    try:
        r = requests.delete(f"{API_URL}/memory/clear", timeout=5)
        return r.json()
    except:
        return {}


def badge_html(level):
    cls = f"badge-{level.lower()}"
    return f'<span class="{cls}">{level}</span>'


# ─────────────────────────────────────────
# Sidebar
# ─────────────────────────────────────────

with st.sidebar:
    st.markdown("## 🧠 Digital Twin")
    st.markdown("---")

    # API status
    api_ok = check_api()
    if api_ok:
        st.markdown("🟢 **API Connected**")
    else:
        st.markdown("🔴 **API Offline** — run `uvicorn backend.main:app`")

    st.markdown("---")

    # User name
    user_name = st.text_input("Your Name", placeholder="e.g. Nami", key="user_name")

    st.markdown("---")
    st.markdown("### 🗂 Memory")

    memory = get_memory()
    profile = memory.get("profile", {})
    history = memory.get("history", [])
    patterns = memory.get("recurring_patterns", [])

    st.markdown(f"""
    <div class="metric-box">
        <div class="metric-value">{len(history)}</div>
        <div class="metric-label">Sessions</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("")

    if profile.get("focus_area"):
        st.markdown(f"**Focus:** `{profile['focus_area']}`")
    if profile.get("priority_style"):
        st.markdown(f"**Style:** `{profile['priority_style']}`")
    if patterns:
        st.markdown(f"**Patterns:** {len(patterns)} detected")

    st.markdown("---")

    if st.button("🗑 Clear Memory", use_container_width=True):
        clear_memory()
        st.success("Memory cleared!")
        st.rerun()

    st.markdown("---")
    st.markdown("""
    <div style='font-size:0.75rem; color:#334455; line-height:1.6;'>
    <strong style='color:#445566;'>AI Digital Twin v1.0</strong><br>
    Powered by <strong>Groq</strong> + <strong>LLaMA 3 70B</strong><br>
    FastAPI · Streamlit · JSON Memory
    </div>
    """, unsafe_allow_html=True)


# ─────────────────────────────────────────
# Main Header
# ─────────────────────────────────────────

st.markdown("""
<div style='margin-bottom: 2rem;'>
    <h1 style='margin-bottom: 0.2rem;'>🧠 AI Digital Twin</h1>
    <p style='color: #445566; font-size: 0.95rem; margin-top: 0;'>
        Your context-aware, memory-driven AI that thinks and decides like you.
    </p>
</div>
""", unsafe_allow_html=True)

tabs = st.tabs(["⚡ Analyze", "🗄 Memory", "📜 History"])

# ─────────────────────────────────────────
# TAB 1: ANALYZE
# ─────────────────────────────────────────

with tabs[0]:
    col1, col2 = st.columns([1, 1], gap="large")

    with col1:
        st.markdown("### 📥 Your Context")
        email = st.text_area(
            "Email / Messages",
            placeholder="Paste emails, Slack messages, or any communication...",
            height=140,
            key="email_input"
        )
        notes = st.text_area(
            "Notes / Thoughts",
            placeholder="Meeting notes, random thoughts, ideas, observations...",
            height=120,
            key="notes_input"
        )
        tasks = st.text_area(
            "Tasks / To-Do",
            placeholder="What needs to be done? Any deadlines or priorities...",
            height=120,
            key="tasks_input"
        )

        analyze_btn = st.button("🚀 Activate Digital Twin", use_container_width=True)

    with col2:
        st.markdown("### 🤖 Decision Output")

        if analyze_btn:
            if not api_ok:
                st.error("❌ API is offline. Start with: `uvicorn backend.main:app --reload`")
            elif not any([email.strip(), notes.strip(), tasks.strip()]):
                st.warning("⚠️ Provide at least one input (email, notes, or tasks).")
            else:
                with st.spinner("🧠 Twin is thinking..."):
                    result = call_analyze(email, notes, tasks, user_name)

                if result.get("success"):
                    d = result["decision"]
                    ca = result.get("context_analysis", {})

                    # Summary + Priority
                    priority = d.get("priority_level", "MEDIUM")
                    st.markdown(f"""
                    <div class="twin-card">
                        <div style='display:flex; justify-content:space-between; align-items:flex-start;'>
                            <div>
                                <div style='font-size:0.75rem; color:#445566; text-transform:uppercase; letter-spacing:0.1em; margin-bottom:0.4rem;'>SITUATION SUMMARY</div>
                                <div style='font-size:0.95rem; color:#c8d8e8; line-height:1.6;'>{d.get('summary', '')}</div>
                            </div>
                            <div style='margin-left:1rem; flex-shrink:0;'>{badge_html(priority)}</div>
                        </div>
                        <div style='margin-top:1rem; padding-top:0.8rem; border-top:1px solid #1e2d3d;'>
                            <span style='font-size:0.75rem; color:#445566; text-transform:uppercase; letter-spacing:0.1em;'>TOP PRIORITY → </span>
                            <span style='color:#00d4ff; font-weight:600;'>{d.get('top_priority', '')}</span>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

                    # Action Plan
                    st.markdown("**⚡ Action Plan**")
                    for step in d.get("action_plan", []):
                        st.markdown(f"""
                        <div class="action-step">
                            <div class="step-num">STEP {step.get('step', '?')}</div>
                            <div style='color:#e2e8f0; margin-top:0.2rem; font-weight:500;'>{step.get('action', '')}</div>
                            <div class="step-why">↳ {step.get('why', '')}</div>
                            <div class="step-time">⏱ {step.get('time_estimate', '')}</div>
                        </div>
                        """, unsafe_allow_html=True)

                    # Insights
                    insights = d.get("insights", [])
                    if insights:
                        st.markdown("**💡 Insights**")
                        pills_html = "".join([f'<span class="insight-pill">💡 {i}</span>' for i in insights])
                        st.markdown(f'<div style="margin-bottom:1rem;">{pills_html}</div>', unsafe_allow_html=True)

                    # Risks + Patterns side by side
                    r1, r2 = st.columns(2)

                    with r1:
                        risks = d.get("risks", [])
                        if risks:
                            st.markdown("**⚠️ Risks**")
                            for r in risks:
                                st.markdown(f'<div class="risk-item">⚠ {r}</div>', unsafe_allow_html=True)

                    with r2:
                        patterns = d.get("patterns_detected", [])
                        if patterns:
                            st.markdown("**🔁 Patterns**")
                            for p in patterns:
                                st.markdown(f'<div class="pattern-item">↺ {p}</div>', unsafe_allow_html=True)

                    # Twin Reasoning
                    twin_reason = d.get("twin_reasoning", "")
                    if twin_reason:
                        st.markdown("**🧠 Twin Reasoning**")
                        st.markdown(f'<div class="reasoning-box">"{twin_reason}"</div>', unsafe_allow_html=True)

                    # Context stats
                    st.markdown("")
                    m1, m2, m3 = st.columns(3)
                    with m1:
                        tone = ca.get("emotional_tone", "neutral")
                        st.markdown(f'<div class="metric-box"><div class="metric-value" style="font-size:1.2rem;">🌡 {tone.title()}</div><div class="metric-label">Emotional Tone</div></div>', unsafe_allow_html=True)
                    with m2:
                        complexity = ca.get("complexity_score", 5)
                        st.markdown(f'<div class="metric-box"><div class="metric-value">{complexity}/10</div><div class="metric-label">Complexity</div></div>', unsafe_allow_html=True)
                    with m3:
                        urgent_count = len(ca.get("urgent_items", []))
                        st.markdown(f'<div class="metric-box"><div class="metric-value">{urgent_count}</div><div class="metric-label">Urgent Items</div></div>', unsafe_allow_html=True)

                else:
                    err = result.get("detail") or result.get("error", "Unknown error")
                    st.error(f"❌ Error: {err}")
        else:
            # Placeholder when no result yet
            st.markdown("""
            <div class="twin-card" style="text-align:center; padding: 3rem 1rem; color:#334455;">
                <div style="font-size: 3rem; margin-bottom: 1rem;">🧬</div>
                <div style="font-size: 1rem; color: #556677;">Your Digital Twin is ready.</div>
                <div style="font-size: 0.82rem; color: #334455; margin-top: 0.5rem;">Fill in your context and click Activate.</div>
            </div>
            """, unsafe_allow_html=True)


# ─────────────────────────────────────────
# TAB 2: MEMORY
# ─────────────────────────────────────────

with tabs[1]:
    st.markdown("### 🗄 Memory State")

    mem = get_memory()

    col_a, col_b = st.columns(2)

    with col_a:
        st.markdown("**👤 Profile**")
        profile = mem.get("profile", {})
        for k, v in profile.items():
            if v:
                st.markdown(f"""
                <div class="twin-card" style="padding: 0.6rem 1rem; margin-bottom: 0.4rem;">
                    <span style="color:#445566; font-size:0.75rem; text-transform:uppercase;">{k.replace('_', ' ')}</span>
                    <br><span style="color:#e2e8f0;">{v}</span>
                </div>
                """, unsafe_allow_html=True)

        st.markdown("**⚙️ Preferences**")
        prefs = mem.get("preferences", {})
        for k, v in prefs.items():
            st.markdown(f"""
            <div class="twin-card" style="padding: 0.6rem 1rem; margin-bottom: 0.4rem;">
                <span style="color:#445566; font-size:0.75rem; text-transform:uppercase;">{k.replace('_', ' ')}</span>
                <br><span style="color:#e2e8f0;">{v}</span>
            </div>
            """, unsafe_allow_html=True)

    with col_b:
        st.markdown("**🔁 Recurring Patterns**")
        for p in mem.get("recurring_patterns", []):
            st.markdown(f'<div class="pattern-item">↺ {p}</div>', unsafe_allow_html=True)

        st.markdown("**⚠️ Weak Areas**")
        for w in mem.get("weak_areas", []):
            st.markdown(f'<div class="risk-item">⚠ {w}</div>', unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("**📦 Raw Memory JSON**")
    st.json(mem)


# ─────────────────────────────────────────
# TAB 3: HISTORY
# ─────────────────────────────────────────

with tabs[2]:
    st.markdown("### 📜 Session History")

    mem = get_memory()
    history = list(reversed(mem.get("history", [])))

    if not history:
        st.markdown("""
        <div class="twin-card" style="text-align:center; padding:2rem; color:#334455;">
            No sessions yet. Analyze something first!
        </div>
        """, unsafe_allow_html=True)
    else:
        for i, entry in enumerate(history):
            ts = entry.get("timestamp", "")
            try:
                dt = datetime.fromisoformat(ts)
                ts_display = dt.strftime("%b %d, %Y — %H:%M")
            except:
                ts_display = ts

            priority = entry.get("priority_level", "LOW")
            top_p = entry.get("top_priority", "—")
            tone = entry.get("emotional_tone", "neutral")
            complexity = entry.get("complexity_score", 5)
            patterns = entry.get("patterns_detected", [])

            st.markdown(f"""
            <div class="twin-card">
                <div style="display:flex; justify-content:space-between; align-items:center;">
                    <span style="color:#445566; font-size:0.78rem; font-family:'JetBrains Mono',monospace;">{ts_display}</span>
                    {badge_html(priority)}
                </div>
                <div style="margin-top:0.6rem; color:#e2e8f0; font-weight:500;">→ {top_p}</div>
                <div style="margin-top:0.4rem; display:flex; gap:1rem; font-size:0.78rem; color:#5577aa;">
                    <span>🌡 {tone.title()}</span>
                    <span>⚡ Complexity: {complexity}/10</span>
                    <span>🔁 {len(patterns)} patterns</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
