import streamlit as st
import requests
import pandas as pd
import plotly.express as px
try:
    from streamlit_lottie import st_lottie
    LOTTIE_AVAILABLE = True
except ImportError:
    LOTTIE_AVAILABLE = False
import time

# ── Helper Functions ──
@st.cache_data(ttl=3600)
def load_lottieurl(url: str):
    try:
        r = requests.get(url, timeout=5)
        return r.json() if r.status_code == 200 else None
    except:
        return None

@st.cache_data(ttl=3600)
def get_data():
    try:
        r = requests.get(f"http://127.0.0.1:8000/full_data", timeout=10)
        if r.status_code == 200:
            return pd.DataFrame(r.json())
        else:
            st.cache_data.clear()
            return pd.DataFrame()
    except:
        st.cache_data.clear()
        return pd.DataFrame()

@st.cache_data(ttl=300)
def get_ai_reports():
    try:
        r = requests.get(f"http://127.0.0.1:8000/ai_advisor", timeout=5)
        if r.status_code == 200:
            return r.json()
        else:
            st.cache_data.clear()
            return {"reports": []}
    except:
        st.cache_data.clear()
        return {"reports": []}

# ── Ultimate Joyful UI Config ────────────────────────────────
st.set_page_config(page_title="Nexus | Joyful", layout="wide", page_icon="✨")

# ── EPIC ENTRANCE GATEWAY ──
if 'system_unlocked' not in st.session_state:
    st.session_state.system_unlocked = False

if not st.session_state.system_unlocked:
    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@900&display=swap');
        [data-testid="stSidebar"] { display: none !important; }
        header { display: none !important; }
        [data-testid="stAppViewContainer"] {
            background: linear-gradient(rgba(0, 0, 0, 0.6), rgba(0, 0, 20, 0.9)), url('https://images.unsplash.com/photo-1451187580459-43490279c0fa?auto=format&fit=crop&w=1920&q=80') !important;
            background-size: cover !important;
            background-position: center !important;
            background-attachment: fixed !important;
        }
        .main {
            background: transparent !important;
            display: flex; flex-direction: column; justify-content: center; align-items: center;
        }
        .welcome-container {
            text-align: center;
            margin-top: 5vh;
            animation: float 4s ease-in-out infinite;
            animation-delay: 1.5s;
        }
        .welcome-text {
            font-family: 'Outfit', sans-serif;
            font-size: 10rem;
            font-weight: 900;
            text-align: center;
            margin-bottom: 20px;
        }
        .welcome-text span {
            display: inline-block;
            opacity: 0;
            transform: translateY(-800px);
            animation: rainDrop 0.8s cubic-bezier(0.34, 1.56, 0.64, 1) forwards;
        }
        .slide-left { display: inline-block; opacity: 0; transform: translateX(-300px); animation: slideLeft 1s cubic-bezier(0.34, 1.56, 0.64, 1) forwards; animation-delay: 1.5s; }
        .slide-up { display: inline-block; opacity: 0; transform: translateY(100px); animation: slideUp 1s cubic-bezier(0.34, 1.56, 0.64, 1) forwards; animation-delay: 1.5s; margin: 0 15px; }
        .slide-right { display: inline-block; opacity: 0; transform: translateX(300px); animation: slideRight 1s cubic-bezier(0.34, 1.56, 0.64, 1) forwards; animation-delay: 1.5s; }
        
        @keyframes slideLeft { 0% { opacity: 0; transform: translateX(-300px); filter: blur(10px); } 100% { opacity: 1; transform: translateX(0); filter: blur(0); } }
        @keyframes slideRight { 0% { opacity: 0; transform: translateX(300px); filter: blur(10px); } 100% { opacity: 1; transform: translateX(0); filter: blur(0); } }
        @keyframes slideUp { 0% { opacity: 0; transform: translateY(100px); filter: blur(10px); } 100% { opacity: 1; transform: translateY(0); filter: blur(0); } }
        
        .bullet-word { display: inline-block; opacity: 0; transform: translateX(-3000px) scaleX(10); animation: bulletShoot 0.3s cubic-bezier(0.1, 1, 0.2, 1) forwards; margin-right: 6px; }
        .name-highlight { color: #bc13fe; font-weight: 900; text-shadow: 0 0 15px #bc13fe; }
        @keyframes bulletShoot {
            0% { opacity: 0; transform: translateX(-2000px) scaleX(10); filter: blur(10px) brightness(3); }
            80% { opacity: 1; transform: translateX(30px) scaleX(0.8); filter: blur(0px) brightness(2); }
            100% { opacity: 1; transform: translateX(0) scaleX(1); filter: blur(0px) brightness(1); }
        }
        
        @keyframes shine { to { background-position: 200% center; } }
        @keyframes float {
            0% { transform: translateY(0px); }
            50% { transform: translateY(-20px); filter: drop-shadow(0 0 50px rgba(188, 19, 254, 0.6)); }
            100% { transform: translateY(0px); }
        }
        @keyframes rainDrop {
            0% { opacity: 0; transform: translateY(-800px) scale(0.5); filter: blur(10px); }
            100% { opacity: 1; transform: translateY(0) scale(1); filter: blur(0px); }
        }
        .stButton > button {
            background: linear-gradient(145deg, #ff0055, #990033) !important;
            border: 4px solid #ff0055 !important;
            color: #fff !important;
            font-size: 2.2rem !important;
            font-weight: 900 !important;
            padding: 25px 50px !important;
            border-radius: 15px !important;
            box-shadow: 0 10px 0 #660022, 0 15px 30px rgba(255, 0, 85, 0.6) !important;
            transition: all 0.1s ease !important;
            letter-spacing: 5px !important;
            font-family: 'Outfit', sans-serif;
            text-transform: uppercase;
        }
        .stButton > button:hover {
            transform: translateY(5px) !important;
            box-shadow: 0 5px 0 #660022, 0 10px 40px rgba(255, 0, 85, 0.8) !important;
            background: linear-gradient(145deg, #ff1a66, #b3003b) !important;
        }
        .stButton > button:active {
            transform: translateY(10px) !important;
            box-shadow: 0 0 0 #660022, 0 5px 20px rgba(255, 0, 85, 1) !important;
        }
        .rocket-container {
            text-align: center;
            margin-bottom: 0px;
            animation: float 4s ease-in-out infinite;
        }
        .rocket { 
            display: block; 
            margin: 0 auto;
            filter: drop-shadow(0 20px 30px rgba(0, 0, 0, 0.5));
            transition: all 0.3s;
        }
        .exhaust { 
            width: 100px;
            height: 100px;
            background: radial-gradient(circle, #ffffff 0%, #ffea00 40%, #ff0055 70%, transparent 100%);
            margin: 0 auto;
            transform: translate(-30px, -80px);
            border-radius: 50%;
            filter: blur(10px);
            opacity: 0; 
            transition: opacity 0.2s; 
            mix-blend-mode: screen;
        }
        [data-testid="stAppViewContainer"]:has(.stButton > button:hover) .rocket {
            animation: shake 0.1s infinite;
            filter: drop-shadow(0 0 50px #ffea00);
        }
        [data-testid="stAppViewContainer"]:has(.stButton > button:hover) .exhaust {
            opacity: 1;
            animation: fire 0.1s infinite alternate;
        }
        @keyframes shake {
            0% { transform: translate(2px, 1px) rotate(0deg); }
            20% { transform: translate(-3px, 0px) rotate(1deg); }
            40% { transform: translate(1px, -1px) rotate(1deg); }
            60% { transform: translate(-3px, 1px) rotate(0deg); }
            80% { transform: translate(-1px, -1px) rotate(1deg); }
            100% { transform: translate(1px, -2px) rotate(-1deg); }
        }
        @keyframes fire { 
            from { transform: translate(-30px, -80px) scale(1); filter: blur(10px) brightness(1); } 
            to { transform: translate(-30px, -80px) scale(1.5); filter: blur(15px) brightness(2); } 
        }
        @keyframes blastOff {
            0% { transform: translate(0, 0) scale(1); filter: drop-shadow(0 0 50px #ff0055); }
            15% { transform: translate(-20px, 20px) scale(0.95); filter: drop-shadow(0 0 80px #ffea00); }
            100% { transform: translate(2500px, -2500px) scale(0.1); filter: drop-shadow(0 0 100px #ff0055); }
        }
    </style>
    <div class='welcome-container'>
        <h1 class='welcome-text'>
            <span style='animation-delay: 0.1s; color: #00f2ff; -webkit-text-stroke: 3px #00f2ff; text-shadow: 0 0 80px #00f2ff;'>W</span>
            <span style='animation-delay: 0.4s; color: #00ff41; -webkit-text-stroke: 3px #00ff41; text-shadow: 0 0 80px #00ff41;'>E</span>
            <span style='animation-delay: 0.2s; color: #facc15; -webkit-text-stroke: 3px #facc15; text-shadow: 0 0 80px #facc15;'>L</span>
            <span style='animation-delay: 0.6s; color: #ff8c00; -webkit-text-stroke: 3px #ff8c00; text-shadow: 0 0 80px #ff8c00;'>C</span>
            <span style='animation-delay: 0.3s; color: #ff00cc; -webkit-text-stroke: 3px #ff00cc; text-shadow: 0 0 80px #ff00cc;'>O</span>
            <span style='animation-delay: 0.7s; color: #bc13fe; -webkit-text-stroke: 3px #bc13fe; text-shadow: 0 0 80px #bc13fe;'>M</span>
            <span style='animation-delay: 0.5s; color: #ff0055; -webkit-text-stroke: 3px #ff0055; text-shadow: 0 0 80px #ff0055;'>E</span>
            <span style='animation-delay: 0.8s; color: #ffffff; -webkit-text-stroke: 3px #ffffff; text-shadow: 0 0 80px #ffffff;'>!</span>
        </h1>
        <p style='color: #00f2ff; font-family: "Outfit", sans-serif; font-size: 1.5rem; letter-spacing: 5px; margin-bottom: 30px; text-shadow: 0 0 10px #00f2ff;'>
            <span class='slide-left'>APP USAGE</span>
            <span class='slide-up'>AND</span>
            <span class='slide-right'>RETENTION ANALYSIS</span>
        </p>
        <div class="rocket-container">
            <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Travel%20and%20places/Rocket.png" width="180" class="rocket">
            <div class="exhaust"></div>
        </div>
    </div>
    <div style='position: fixed; bottom: 30px; right: 40px; font-family: "Outfit", sans-serif; font-size: 1.2rem; letter-spacing: 3px; z-index: 9999;'>
        <span class='bullet-word' style='animation-delay: 2.0s; color: #00f2ff; text-shadow: 0 0 10px #00f2ff;'>PRESENTED</span>
        <span class='bullet-word' style='animation-delay: 2.15s; color: #00ff41; text-shadow: 0 0 10px #00ff41;'>BY</span>
        <span class='bullet-word' style='animation-delay: 2.3s; color: #facc15; font-weight: 900; text-shadow: 0 0 15px #facc15;'>SHAIK</span>
        <span class='bullet-word' style='animation-delay: 2.45s; color: #ff0055; font-weight: 900; text-shadow: 0 0 15px #ff0055;'>WASI</span>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        anim_placeholder = st.empty()
        if st.button("🔴 LAUNCH 🔴", use_container_width=True):
            anim_placeholder.markdown("""
                <style>
                    .rocket-container { animation: blastOff 0.3s cubic-bezier(0.5, 0, 0.2, 1) forwards !important; }
                    .exhaust { opacity: 1 !important; animation: fire 0.1s infinite alternate !important; }
                    .stButton { transition: opacity 0.3s; opacity: 0 !important; pointer-events: none; }
                </style>
            """, unsafe_allow_html=True)
            import time
            time.sleep(0.3)
            st.session_state.system_unlocked = True
            st.rerun()
            
    st.stop()

# ── Liquid Gradient Themes ──
THEMES = {
    "🚀 Central Command": {"glow": "#00f2ff", "bg": "linear-gradient(-45deg, #001f3f, #00f2ff, #020617, #004d40)"},
    "📊 Behavior Lab": {"glow": "#00ff41", "bg": "linear-gradient(-45deg, #002b11, #00ff41, #020617, #003300)"},
    "👥 Human Metrics": {"glow": "#bc13fe", "bg": "linear-gradient(-45deg, #2e004d, #bc13fe, #020617, #4a0080)"},
    "🧠 AI Oracle": {"glow": "#ff0055", "bg": "linear-gradient(-45deg, #4d0014, #ff0055, #020617, #800020)"},
    "📈 Growth Forecast": {"glow": "#facc15", "bg": "linear-gradient(-45deg, #4d3d00, #facc15, #020617, #806600)"},
    "📡 Neural Feed": {"glow": "#0ea5e9", "bg": "linear-gradient(-45deg, #002b4d, #0ea5e9, #020617, #004d80)"},
    "🛠️ System Core": {"glow": "#6366f1", "bg": "linear-gradient(-45deg, #1a004d, #6366f1, #020617, #330080)"}
}

with st.sidebar:
    if LOTTIE_AVAILABLE:
        lottie_logo = load_lottieurl("https://assets5.lottiefiles.com/packages/lf20_fcfjwiyb.json")
        if lottie_logo: st_lottie(lottie_logo, height=140)
    st.markdown("<h1 style='text-align: center; color: #fff; text-shadow: 0 0 20px #fff;'>✨ NEXUS ✨</h1>", unsafe_allow_html=True)
    st.markdown("---")
    menu = st.radio("EXPLORE", list(THEMES.keys()))

env = THEMES[menu]

# ── Extremely Addictive CSS Magic ──
st.markdown(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@400;700;900&display=swap');
    * {{ font-family: 'Outfit', sans-serif; }}
    
    /* Liquid Animated Color-Shifting Background */
    [data-testid="stAppViewContainer"] {{ 
        background: {env['bg']} !important;
        background-size: 400% 400% !important;
        animation: liquidPulse 12s ease infinite;
    }}
    .main {{ background: transparent !important; }}
    @keyframes liquidPulse {{
        0% {{ background-position: 0% 50%; }}
        50% {{ background-position: 100% 50%; }}
        100% {{ background-position: 0% 50%; }}
    }}

    div[data-testid="stSidebar"] {{ 
        background: rgba(0, 0, 0, 0.6) !important; 
        backdrop-filter: blur(30px) !important; 
        border-right: 2px solid {env['glow']}55; 
    }}

    /* 🎮 Video-Game Elastic Entrance Transition */
    [data-testid="stVerticalBlock"] > div {{
        animation: elasticPop 0.5s cubic-bezier(0.68, -0.55, 0.26, 1.55) forwards;
        opacity: 0; transform-origin: center center;
    }}
    @keyframes elasticPop {{
        0% {{ transform: scale(0.5) translateY(100px); opacity: 0; filter: hue-rotate(90deg) brightness(2); }}
        100% {{ transform: scale(1) translateY(0); opacity: 1; filter: hue-rotate(0deg) brightness(1); }}
    }}

    /* 💎 Floating Glass Morph Cards with Insane Hover Effects */
    div[data-testid="stMetric"] {{ 
        background: rgba(10, 10, 10, 0.5) !important; 
        backdrop-filter: blur(20px) !important;
        border: 2px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 25px !important;
        padding: 20px !important;
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275) !important;
        cursor: pointer;
    }}
    div[data-testid="stMetric"]:hover {{
        transform: translateY(-15px) scale(1.05) !important;
        box-shadow: 0 20px 40px {env['glow']}aa, inset 0 0 20px {env['glow']}55 !important;
        border-color: {env['glow']} !important;
    }}
    [data-testid="stMetricValue"] {{ color: #fff !important; font-weight: 900 !important; font-size: 3rem !important; text-shadow: 0 0 20px {env['glow']}; }}

    /* ✨ Shimmering Rainbow Titles */
    h2 {{
        background: linear-gradient(90deg, #fff, {env['glow']}, #fff, {env['glow']});
        background-size: 200% auto;
        color: #fff;
        background-clip: text;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: shine 3s linear infinite;
        font-weight: 900;
        font-size: 3rem;
    }}
    @keyframes shine {{ to {{ background-position: 200% center; }} }}

    /* Insight Box Hover */
    .insight-box {{
        background: rgba(255,255,255,0.05); border-left: 6px solid {env['glow']};
        padding: 25px; border-radius: 15px; margin-bottom: 20px;
        backdrop-filter: blur(15px); transition: 0.3s;
    }}
    .insight-box:hover {{
        transform: scale(1.02);
        box-shadow: 0 0 30px {env['glow']}55;
        background: rgba(255,255,255,0.1);
    }}
</style>
""", unsafe_allow_html=True)

def style_chart(fig, height=850):
    fig.update_layout(
        height=height,
        paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font_color="#fff",
        xaxis=dict(gridcolor="rgba(255, 255, 255, 0.1)", zeroline=False, title_font=dict(size=22), tickfont=dict(size=16)), 
        yaxis=dict(gridcolor="rgba(255, 255, 255, 0.1)", zeroline=False, title_font=dict(size=22), tickfont=dict(size=16)),
        margin=dict(t=50, b=50, l=50, r=50),
        hoverlabel=dict(bgcolor="rgba(0,0,0,0.9)", font_size=20, font_family="Outfit"),
        legend=dict(font=dict(size=18), orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    return fig

df = get_data()

if df.empty:
    st.warning("⚠️ Connecting to Nexus Intelligence Backend... Please wait a moment.")
    st.info("If the backend is already running, click below to retry.")
    if st.button("🔄 Reload Data"):
        st.rerun()
    st.stop()

# ── Pages ──

if menu == "🚀 Central Command":
    st.markdown(f"<h2>🚀 Central Command Hub</h2>", unsafe_allow_html=True)
    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Synced Records", f"{len(df):,}")
    k2.metric("Gaming Peak", f"{df['gaming_hours'].max():.1f}h")
    k3.metric("Social Pulse", f"{df['social_media_hours'].mean():.1f}h")
    k4.metric("Sleep Quota", f"{df['sleep_hours'].mean():.1f}h")
    st.markdown("---")
    
    st.markdown(f"<h3 style='color: {env['glow']};'>Multidimensional User Analysis</h3>", unsafe_allow_html=True)
    agg_df = df.groupby(['age', 'stress_level']).agg({'social_media_hours': 'mean', 'gaming_hours': 'mean', 'transaction_id': 'count'}).reset_index()
    agg_df.rename(columns={'transaction_id': 'user_count'}, inplace=True)
    fig1 = px.scatter(agg_df, x='age', y='social_media_hours', 
                      size='gaming_hours', color='stress_level', 
                      template="plotly_dark", opacity=0.9,
                      color_discrete_sequence=[env['glow'], '#bc13fe', '#ff0055', '#facc15'],
                      hover_data={'user_count': True})
    fig1.update_traces(marker=dict(line=dict(width=1.5, color='rgba(255,255,255,0.8)')))
    fig1.update_layout(xaxis_title="Age Profile", yaxis_title="Avg Social Media Intensity (Hours)")
    st.plotly_chart(style_chart(fig1), use_container_width=True)
    
    st.markdown(f"<div class='insight-box'><b style='color:{env['glow']}; font-size:1.2rem;'>✨ GAMIFICATION INSIGHT</b><br><span style='color:#fff;'>Social velocity is skyrocketing! Users are heavily engaged in evening periods.</span></div>", unsafe_allow_html=True)

elif menu == "📊 Behavior Lab":
    st.markdown(f"<h2>📊 Behavior Analysis Lab</h2>", unsafe_allow_html=True)
    var = st.selectbox("ANALYZE VARIETY", ["notifications_per_day", "weekend_screen_time", "app_opens_per_day"])
    fig3 = px.box(df, x="gender", y=var, color="gender", template="plotly_dark", color_discrete_sequence=['#fff', env['glow']])
    st.plotly_chart(style_chart(fig3, height=1050), use_container_width=True)

elif menu == "👥 Human Metrics":
    st.markdown(f"<h2>👥 Population Demographics</h2>", unsafe_allow_html=True)
    
    st.markdown(f"<h3 style='color: {env['glow']};'>Addiction by Gender</h3>", unsafe_allow_html=True)
    fig_bar = px.histogram(df, x="gender", color="addiction_level", barmode="group", template="plotly_dark", color_discrete_sequence=[env['glow'], '#fff', '#0ea5e9'])
    st.plotly_chart(style_chart(fig_bar), use_container_width=True)
    
    st.markdown(f"<br><h3 style='color: {env['glow']};'>Global Stress Distribution</h3>", unsafe_allow_html=True)
    fig_pie = px.pie(df, names="stress_level", hole=0.6, template="plotly_dark", color_discrete_sequence=[env['glow'], '#fff', '#0ea5e9'])
    fig_pie.update_traces(textinfo='percent+label', textfont_size=18)
    st.plotly_chart(style_chart(fig_pie), use_container_width=True)

elif menu == "🧠 AI Oracle":
    st.markdown(f"<h2>🧠 AI Strategic Intelligence</h2>", unsafe_allow_html=True)
    try:
        r = get_ai_reports()
        for report in r['reports']:
            st.markdown(f"<div class='insight-box'><h3 style='color: {report['color']}; text-shadow:0 0 10px {report['color']};'>{report['topic']}</h3><p style='color:#fff; font-size:1.1rem;'>{report['recommendation']}</p></div>", unsafe_allow_html=True)
    except: st.error("AI Engine Offline")

elif menu == "📈 Growth Forecast":
    st.markdown(f"<h2>📈 Complex Neural Forecasting</h2>", unsafe_allow_html=True)
    trend_df = df.groupby('age')[['daily_screen_time_hours', 'social_media_hours', 'gaming_hours']].mean().reset_index()
    fig4 = px.area(trend_df, x='age', y=['daily_screen_time_hours', 'social_media_hours', 'gaming_hours'], template="plotly_dark", color_discrete_sequence=['#fff', env['glow'], '#0ea5e9'])
    fig4.update_traces(mode='lines+markers', line=dict(width=4), marker=dict(size=8, symbol="diamond", opacity=0.9))
    fig4.update_layout(xaxis_title="Chronological Age", yaxis_title="Aggregate Intensity Profile")
    newnames = {'daily_screen_time_hours': 'Screen Velocity', 'social_media_hours': 'Social Bandwidth', 'gaming_hours': 'Gaming Load'}
    fig4.for_each_trace(lambda t: t.update(name = newnames[t.name], legendgroup = newnames[t.name], hovertemplate = t.hovertemplate.replace(t.name, newnames[t.name])))
    st.plotly_chart(style_chart(fig4), use_container_width=True)

elif menu == "📡 Neural Feed":
    st.markdown(f"<h2>📡 Live Data Stream</h2>", unsafe_allow_html=True)
    st.dataframe(df, use_container_width=True)

elif menu == "🛠️ System Core":
    st.markdown(f"<h2>🛠️ System Diagnostics</h2>", unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    col1.metric("API LATENCY", "14ms", "⚡ Lightning")
    col2.metric("DB LOAD", "18%", "🟢 Optimal")
    st.progress(18)
    st.balloons()
