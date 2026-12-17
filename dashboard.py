import streamlit as st
from src.blast_engine import CodeBlastRadiusEngine

st.set_page_config(
    page_title="Code Blast Radius Sentinel",
    page_icon="💥",
    layout="wide",
)

st.markdown(
    """
    <style>
    header[data-testid="stHeader"] {
        display: none;
    }
    .block-container {
        padding-top: 0.6rem !important;
        padding-bottom: 0.6rem !important;
        padding-left: 1.5rem !important;
        padding-right: 1.5rem !important;
    }
    .stApp {
        background-color: #0b0f14;
        color: #ffffff;
    }

    /* Clean Borderless Capital Header */
    .sentinel-header {
        text-align: center;
        padding: 0.2rem 0 0.5rem 0;
        margin-bottom: 0.3rem;
    }
    .sentinel-title {
        color: #d4af37;
        font-size: 2.3rem;
        font-weight: 900;
        letter-spacing: 1.5px;
        text-transform: uppercase;
        margin: 0;
        line-height: 1.15;
    }
    .sentinel-sub {
        color: #ffffff;
        font-size: 1.15rem;
        font-weight: 700;
        letter-spacing: 0.8px;
        text-transform: uppercase;
        margin-top: 0.25rem;
    }

    /* Dark Mode Selectbox Styling */
    div[data-testid="stSelectbox"] label {
        color: #ffffff !important;
        font-size: 1.1rem !important;
        font-weight: 700 !important;
        margin-bottom: 0.2rem !important;
    }
    div[data-testid="stSelectbox"] > div > div {
        background-color: #111827 !important;
        color: #ffffff !important;
        border: 2px solid #d4af37 !important;
        border-radius: 8px !important;
        font-size: 1.15rem !important;
        font-weight: 700 !important;
    }
    div[data-testid="stSelectbox"] svg {
        fill: #d4af37 !important;
    }

    /* Compact Metric Cards with Pure White Labels */
    .metric-card {
        background-color: #111827;
        border: 2px solid #10b981;
        border-radius: 10px;
        padding: 0.5rem 0.5rem;
        text-align: center;
        margin-top: 0.25rem;
        margin-bottom: 0.35rem;
    }
    .metric-card-gold {
        background-color: #111827;
        border: 2px solid #d4af37;
        border-radius: 10px;
        padding: 0.5rem 0.5rem;
        text-align: center;
        margin-top: 0.25rem;
        margin-bottom: 0.35rem;
    }
    .metric-label {
        font-size: 1.1rem;
        color: #ffffff;
        font-weight: 800;
        letter-spacing: 0.5px;
        text-transform: uppercase;
    }
    .metric-value {
        font-size: 2.05rem;
        font-weight: 900;
        color: #ffffff;
        margin-top: 0.1rem;
        line-height: 1.2;
    }

    /* Section Headings */
    .section-heading {
        color: #ffffff;
        font-size: 1.4rem;
        font-weight: 800;
        margin-top: 0.2rem;
        margin-bottom: 0.45rem;
    }

    /* Equal Height Bottom Panels with Enlarged Mobile-Friendly Typography */
    .list-box, .gold-box {
        background-color: #111827;
        border-radius: 10px;
        padding: 1.1rem 1.35rem;
        min-height: 315px;
        color: #ffffff;
    }
    .list-box {
        border: 2px solid #10b981;
    }
    .gold-box {
        border: 2px solid #d4af37;
    }
    .sub-gold-label {
        color: #facc15;
        font-size: 1.28rem;
        font-weight: 800;
        letter-spacing: 0.4px;
        display: block;
        margin-bottom: 0.45rem;
    }
    .clean-list {
        list-style: none;
        padding-left: 0.2rem;
        margin-top: 0;
        margin-bottom: 1.1rem;
    }
    .clean-list li {
        margin-bottom: 0.55rem;
        font-size: 1.25rem;
        font-weight: 700;
    }
    .mod-pill {
        background-color: #1e293b;
        color: #34d399;
        padding: 0.25rem 0.7rem;
        border-radius: 6px;
        font-family: monospace;
        font-size: 1.25rem;
        font-weight: 700;
        border: 1.5px solid #10b981;
        display: inline-block;
    }
    .test-pill {
        background-color: #1e293b;
        color: #fde047;
        padding: 0.25rem 0.7rem;
        border-radius: 6px;
        font-family: monospace;
        font-size: 1.25rem;
        font-weight: 700;
        border: 1.5px solid #d4af37;
        display: inline-block;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="sentinel-header">
        <div class="sentinel-title">💥 CODE BLAST RADIUS SENTINEL</div>
        <div class="sentinel-sub">ZERO-LLM AST &amp; DIRECTED GRAPH CHANGE-IMPACT AUDITOR</div>
    </div>
    """,
    unsafe_allow_html=True,
)

engine = CodeBlastRadiusEngine(repo_dir="sample_repo")
modules = engine.get_all_modules()

# పేజీ ఓపెన్ చేయగానే ఏదీ సెలెక్ట్ కాకుండా బ్లాంక్‌గా (Placeholder) రావడానికి:
selected_module = st.selectbox(
    "TARGET FILE / MODULE TO SIMULATE CHANGE:",
    options=modules,
    index=None,
    placeholder="-- Select a Python file to simulate Blast Radius --",
)

if selected_module is None:
    st.markdown(
        """
        <div class="list-box" style="text-align:center; padding: 3rem; margin-top: 1.5rem; border: 2px dashed #d4af37;">
            <span style="color:#d4af37; font-size:1.5rem; font-weight:800;">
                👆 Ready to Audit
            </span><br><br>
            <span style="color:#ffffff; font-size:1.2rem;">
                Select a module from the dropdown above to calculate its live Blast Radius &amp; Pytest Targets.
            </span>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.stop()

# మీరు ఏదైనా ఫైల్ సెలెక్ట్ చేసిన వెంటనే ఇక్కడి నుండి కింది కోడ్ ఆటోమేటిక్‌గా రన్ అవుతుంది:
report = engine.calculate_blast_radius(selected_module)

risk_color = (
    "#ef4444" if report.risk_tier == "CRITICAL"
    else "#f59e0b" if report.risk_tier == "MEDIUM"
    else "#10b981"
)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(
        f"""
        <div class="metric-card-gold">
            <div class="metric-label">RISK TIER</div>
            <div class="metric-value" style="color:{risk_color};">{report.risk_tier}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col2:
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">BLAST RADIUS</div>
            <div class="metric-value">{report.blast_radius_percentage}%</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col3:
    st.markdown(
        f"""
        <div class="metric-card-gold">
            <div class="metric-label">IMPACTED FILES</div>
            <div class="metric-value">{report.total_impacted_count} / {report.total_modules_scanned - 1}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col4:
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">TESTS TO RUN</div>
            <div class="metric-value">{len(report.recommended_test_targets)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

c_left, c_right = st.columns(2)

with c_left:
    st.markdown('<div class="section-heading">🔗 Dependency Ripple Propagation</div>', unsafe_allow_html=True)
    direct_html = (
        "".join([f'<li>⚡ <span class="mod-pill">{m}</span></li>' for m in report.direct_dependents])
        if report.direct_dependents
        else "<li><b>None (Leaf Node)</b></li>"
    )
    trans_html = (
        "".join([f'<li>🌊 <span class="mod-pill">{m}</span></li>' for m in report.transitive_dependents])
        if report.transitive_dependents
        else "<li><b>None</b></li>"
    )
    st.markdown(
        f"""
        <div class="list-box">
            <span class="sub-gold-label">DIRECT DEPENDENTS (SINGLE-HOP):</span>
            <ul class="clean-list">{direct_html}</ul>
            <span class="sub-gold-label">TRANSITIVE RIPPLE (MULTI-HOP):</span>
            <ul class="clean-list" style="margin-bottom:0;">{trans_html}</ul>
        </div>
        """,
        unsafe_allow_html=True,
    )

with c_right:
    st.markdown('<div class="section-heading">🧪 Targeted Regression Test Plan</div>', unsafe_allow_html=True)
    tests_html = "".join(
        [f'<li>✅ <span class="test-pill">{t}</span></li>' for t in report.recommended_test_targets]
    )
    st.markdown(
        f"""
        <div class="gold-box">
            <span class="sub-gold-label">MANDATORY PYTEST TARGETS (ZERO WASTE CI):</span>
            <ul class="clean-list" style="margin-bottom:0;">{tests_html}</ul>
        </div>
        """,
        unsafe_allow_html=True,
    )