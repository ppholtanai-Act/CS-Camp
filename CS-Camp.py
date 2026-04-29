import streamlit as st
import math
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots

# ─── Page Configuration ───────────────────────────────────────────────────────
st.set_page_config(
    page_title="GeoFound Pro | ออกแบบฐานราก",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Custom CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=Sarabun:wght@300;400;600;700&family=Space+Mono:wght@400;700&display=swap');

  /* ── Root Variables ── */
  :root {
    --bg:        #0d1117;
    --surface:   #161b22;
    --surface2:  #21262d;
    --border:    #30363d;
    --accent:    #f0a500;
    --accent2:   #e05c00;
    --green:     #3fb950;
    --red:       #f85149;
    --blue:      #58a6ff;
    --text:      #e6edf3;
    --muted:     #8b949e;
    --radius:    12px;
  }

  /* ── Global Reset ── */
  html, body, [class*="css"] {
    font-family: 'Sarabun', sans-serif;
    background-color: var(--bg) !important;
    color: var(--text) !important;
  }

  .block-container { padding: 1.5rem 2rem 3rem; max-width: 1400px; }

  /* ── Header ── */
  .hero {
    background: linear-gradient(135deg, #1a1f2e 0%, #0d1117 50%, #1a1200 100%);
    border: 1px solid var(--border);
    border-top: 3px solid var(--accent);
    border-radius: var(--radius);
    padding: 2rem 2.5rem;
    margin-bottom: 2rem;
    position: relative;
    overflow: hidden;
  }
  .hero::before {
    content: '';
    position: absolute; top: 0; right: 0;
    width: 300px; height: 100%;
    background: radial-gradient(ellipse at 80% 50%, rgba(240,165,0,0.08) 0%, transparent 70%);
  }
  .hero-tag {
    font-family: 'Space Mono', monospace;
    font-size: 0.7rem;
    color: var(--accent);
    letter-spacing: 3px;
    text-transform: uppercase;
    margin-bottom: 0.4rem;
  }
  .hero h1 {
    font-size: 2.2rem;
    font-weight: 700;
    color: var(--text);
    margin: 0 0 0.3rem;
    line-height: 1.2;
  }
  .hero h1 span { color: var(--accent); }
  .hero p { color: var(--muted); font-size: 0.95rem; margin: 0; }

  /* ── Cards ── */
  .card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 1.4rem 1.6rem;
    margin-bottom: 1rem;
  }
  .card-title {
    font-family: 'Space Mono', monospace;
    font-size: 0.72rem;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: var(--accent);
    margin-bottom: 1rem;
    padding-bottom: 0.6rem;
    border-bottom: 1px solid var(--border);
  }

  /* ── Result Boxes ── */
  .result-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
    gap: 0.8rem;
    margin-top: 0.8rem;
  }
  .result-box {
    background: var(--surface2);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 1rem;
    text-align: center;
  }
  .result-box.highlight { border-color: var(--accent); background: rgba(240,165,0,0.06); }
  .result-box.safe     { border-color: var(--green);  background: rgba(63,185,80,0.06); }
  .result-box.danger   { border-color: var(--red);    background: rgba(248,81,73,0.06); }
  .result-label {
    font-size: 0.72rem; color: var(--muted);
    letter-spacing: 1px; text-transform: uppercase; margin-bottom: 0.3rem;
  }
  .result-value { font-family: 'Space Mono', monospace; font-size: 1.5rem; font-weight: 700; color: var(--text); }
  .result-unit  { font-size: 0.7rem; color: var(--muted); margin-top: 0.2rem; }
  .result-box.highlight .result-value { color: var(--accent); }
  .result-box.safe .result-value      { color: var(--green); }
  .result-box.danger .result-value    { color: var(--red); }

  /* ── Formula Display ── */
  .formula-block {
    background: #0d1117;
    border: 1px solid var(--border);
    border-left: 3px solid var(--blue);
    border-radius: 8px;
    padding: 1rem 1.2rem;
    font-family: 'Space Mono', monospace;
    font-size: 0.82rem;
    color: var(--blue);
    margin: 0.6rem 0;
    line-height: 1.7;
  }

  /* ── Status Badge ── */
  .badge {
    display: inline-block;
    padding: 0.3rem 0.9rem;
    border-radius: 20px;
    font-size: 0.78rem;
    font-weight: 600;
    letter-spacing: 1px;
    text-transform: uppercase;
  }
  .badge-safe   { background: rgba(63,185,80,0.15);  color: var(--green); border: 1px solid var(--green); }
  .badge-warn   { background: rgba(240,165,0,0.15);  color: var(--accent); border: 1px solid var(--accent); }
  .badge-danger { background: rgba(248,81,73,0.15);  color: var(--red);   border: 1px solid var(--red); }

  /* ── Sidebar ── */
  [data-testid="stSidebar"] {
    background: var(--surface) !important;
    border-right: 1px solid var(--border) !important;
  }
  [data-testid="stSidebar"] .stSelectbox label,
  [data-testid="stSidebar"] .stSlider label,
  [data-testid="stSidebar"] .stNumberInput label { color: var(--text) !important; font-size: 0.88rem; }

  /* ── Streamlit overrides ── */
  .stSelectbox > div > div { background: var(--surface2) !important; border-color: var(--border) !important; }
  .stNumberInput > div > div > input { background: var(--surface2) !important; color: var(--text) !important; border-color: var(--border) !important; }
  .stSlider .stSlider { background: var(--surface2) !important; }
  div[data-baseweb="select"] { background: var(--surface2) !important; }
  .stMarkdown h3 { color: var(--accent) !important; }
  .stTabs [data-baseweb="tab"] { color: var(--muted) !important; }
  .stTabs [aria-selected="true"] { color: var(--accent) !important; border-bottom-color: var(--accent) !important; }
  hr { border-color: var(--border) !important; }
</style>
""", unsafe_allow_html=True)


# ─── Terzaghi Bearing Capacity Factors ────────────────────────────────────────
def bearing_capacity_factors(phi_deg: float):
    """คำนวณ Bearing Capacity Factors ของ Terzaghi"""
    phi = math.radians(phi_deg)
    if phi_deg == 0:
        Nc = 5.7
        Nq = 1.0
        Ng = 0.0
        return Nc, Nq, Ng

    Kp = math.tan(math.radians(45) + phi / 2) ** 2
    # Terzaghi original formulations
    Nq = (math.exp(2 * math.pi * (0.75 - phi_deg / 360) * math.tan(phi))) / (2 * math.cos(math.radians(45 + phi_deg / 2)) ** 2)
    Nc = (Nq - 1) / math.tan(phi) if phi_deg > 0 else 5.7
    Ng = (math.tan(phi) / 2) * (Kp / math.cos(phi) ** 2 - 1)
    return Nc, Nq, Ng


def calculate_bearing_capacity(foundation_type, B, L, Df, c, phi_deg, gamma, gamma_sub=None, water_table=None):
    """คำนวณ Ultimate Bearing Capacity และ Allowable Bearing Capacity"""
    Nc, Nq, Ng = bearing_capacity_factors(phi_deg)

    # Shape factors (Terzaghi)
    if foundation_type == "Strip (แถบ)":
        sc, sq, sg = 1.0, 1.0, 1.0
    elif foundation_type == "Square (สี่เหลี่ยมจัตุรัส)":
        sc, sq, sg = 1.3, 1.0, 0.8
    elif foundation_type == "Circular (วงกลม)":
        sc, sq, sg = 1.3, 1.0, 0.6
    else:  # Rectangular
        sc = 1 + 0.3 * (B / L)
        sq = 1.0
        sg = 1 - 0.2 * (B / L)

    # Effective unit weight (water table correction)
    gamma_eff = gamma
    if water_table == "ที่ระดับผิวดิน" and gamma_sub:
        gamma_eff = gamma_sub
    elif water_table == "ที่ระดับฐานราก" and gamma_sub:
        gamma_eff = gamma_sub

    # Ultimate bearing capacity: qu = c·Nc·sc + γ·Df·Nq·sq + 0.5·γ·B·Nγ·sγ
    qu = (c * Nc * sc) + (gamma * Df * Nq * sq) + (0.5 * gamma_eff * B * Ng * sg)

    return qu, Nc, Nq, Ng, sc, sq, sg


# ─── Hero Header ──────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <div class="hero-tag">🏗️ Geotechnical Engineering Tool v2.0</div>
  <h1>GeoFound <span>Pro</span></h1>
  <p>ระบบออกแบบฐานรากตื้นด้วยทฤษฎีของ Terzaghi (1943) — คำนวณ Ultimate & Allowable Bearing Capacity</p>
</div>
""", unsafe_allow_html=True)

# ─── Sidebar Inputs ────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## ⚙️ พารามิเตอร์การออกแบบ")
    st.markdown("---")

    st.markdown("### 📐 รูปแบบฐานราก")
    foundation_type = st.selectbox(
        "เลือกรูปแบบฐานราก",
        ["Strip (แถบ)", "Square (สี่เหลี่ยมจัตุรัส)", "Circular (วงกลม)", "Rectangular (สี่เหลี่ยมผืนผ้า)"],
        index=1
    )

    st.markdown("### 📏 ขนาดฐานราก")
    B = st.number_input("ความกว้าง B (m)", min_value=0.3, max_value=20.0, value=1.5, step=0.1)
    if foundation_type == "Rectangular (สี่เหลี่ยมผืนผ้า)":
        L = st.number_input("ความยาว L (m)", min_value=B, max_value=50.0, value=2.5, step=0.1)
    else:
        L = B
    Df = st.number_input("ความลึกฝังดิน Df (m)", min_value=0.3, max_value=10.0, value=1.2, step=0.1)

    st.markdown("### 🪨 คุณสมบัติดิน")
    c = st.number_input("แรงยึดเกาะ c (kN/m²)", min_value=0.0, max_value=500.0, value=20.0, step=1.0)
    phi_deg = st.slider("มุมเสียดทาน φ (°)", min_value=0, max_value=45, value=25, step=1)
    gamma = st.number_input("น้ำหนักดิน γ (kN/m³)", min_value=10.0, max_value=25.0, value=18.0, step=0.5)

    st.markdown("### 💧 ระดับน้ำใต้ดิน")
    water_table = st.selectbox(
        "ตำแหน่งระดับน้ำ",
        ["ไม่มีผล", "ที่ระดับผิวดิน", "ที่ระดับฐานราก"],
        index=0
    )
    gamma_sub = None
    if water_table != "ไม่มีผล":
        gamma_sub = st.number_input("น้ำหนักดินใต้น้ำ γ' (kN/m³)", min_value=5.0, max_value=15.0, value=9.0, step=0.5)

    st.markdown("### 🔒 Safety Factor")
    FS = st.slider("Factor of Safety", min_value=1.5, max_value=4.0, value=3.0, step=0.5)

    st.markdown("### 📦 โหลดออกแบบ")
    Q_applied = st.number_input("โหลดที่กระทำ Q (kN/m² หรือ kPa)", min_value=0.0, max_value=2000.0, value=150.0, step=10.0)

    calc_btn = st.button("🧮 คำนวณ", use_container_width=True, type="primary")

# ─── Calculation ──────────────────────────────────────────────────────────────
qu, Nc, Nq, Ng, sc, sq, sg = calculate_bearing_capacity(
    foundation_type, B, L, Df, c, phi_deg, gamma, gamma_sub, water_table
)
qa = qu / FS
overburden = gamma * Df
qnet_ult = qu - overburden
qnet_allow = qnet_ult / FS

status_color = "safe" if Q_applied <= qa else ("warn" if Q_applied <= qa * 1.2 else "danger")
status_text  = "✅ ปลอดภัย" if Q_applied <= qa else ("⚠️ ใกล้ขีดจำกัด" if Q_applied <= qa * 1.2 else "❌ ไม่ปลอดภัย")
badge_class  = "badge-safe" if Q_applied <= qa else ("badge-warn" if Q_applied <= qa * 1.2 else "badge-danger")

# ─── Main Content Tabs ────────────────────────────────────────────────────────
tab1, tab2, tab3, tab4 = st.tabs(["📊 ผลการคำนวณ", "📈 กราฟวิเคราะห์", "📐 แผนภูมิฐานราก", "📋 สูตรทฤษฎี"])

# ════════════════════════════════════════════════════════════════════════
# TAB 1: Results
# ════════════════════════════════════════════════════════════════════════
with tab1:
    col_l, col_r = st.columns([3, 2])

    with col_l:
        # Bearing Capacity Factors
        st.markdown('<div class="card"><div class="card-title">📐 Bearing Capacity Factors (Terzaghi)</div>', unsafe_allow_html=True)
        st.markdown(f"""
        <div class="result-grid">
          <div class="result-box">
            <div class="result-label">N_c</div>
            <div class="result-value">{Nc:.2f}</div>
            <div class="result-unit">Cohesion factor</div>
          </div>
          <div class="result-box">
            <div class="result-label">N_q</div>
            <div class="result-value">{Nq:.2f}</div>
            <div class="result-unit">Surcharge factor</div>
          </div>
          <div class="result-box">
            <div class="result-label">N_γ</div>
            <div class="result-value">{Ng:.2f}</div>
            <div class="result-unit">Unit weight factor</div>
          </div>
        </div>
        </div>
        """, unsafe_allow_html=True)

        # Shape Factors
        st.markdown(f"""
        <div class="card">
          <div class="card-title">🔷 Shape Factors</div>
          <div class="result-grid">
            <div class="result-box"><div class="result-label">s_c</div><div class="result-value">{sc:.2f}</div></div>
            <div class="result-box"><div class="result-label">s_q</div><div class="result-value">{sq:.2f}</div></div>
            <div class="result-box"><div class="result-label">s_γ</div><div class="result-value">{sg:.2f}</div></div>
          </div>
        </div>
        """, unsafe_allow_html=True)

        # Main Results
        st.markdown(f"""
        <div class="card">
          <div class="card-title">🎯 ผลลัพธ์การรับแรง</div>
          <div class="result-grid">
            <div class="result-box highlight">
              <div class="result-label">qu (Ultimate)</div>
              <div class="result-value">{qu:.1f}</div>
              <div class="result-unit">kN/m²</div>
            </div>
            <div class="result-box">
              <div class="result-label">qnet,ult</div>
              <div class="result-value">{qnet_ult:.1f}</div>
              <div class="result-unit">kN/m²</div>
            </div>
            <div class="result-box safe">
              <div class="result-label">qa (Allowable)</div>
              <div class="result-value">{qa:.1f}</div>
              <div class="result-unit">kN/m²</div>
            </div>
            <div class="result-box">
              <div class="result-label">qnet,allow</div>
              <div class="result-value">{qnet_allow:.1f}</div>
              <div class="result-unit">kN/m²</div>
            </div>
          </div>
        </div>
        """, unsafe_allow_html=True)

    with col_r:
        # Status Check
        ratio = Q_applied / qa if qa > 0 else 999
        st.markdown(f"""
        <div class="card">
          <div class="card-title">✅ การตรวจสอบความปลอดภัย</div>
          <div style="text-align:center; padding: 1rem 0;">
            <div style="font-size:3rem; margin-bottom:0.5rem;">{status_text.split()[0]}</div>
            <span class="badge {badge_class}">{status_text[2:]}</span>
            <div style="margin-top:1.5rem; font-size:0.88rem; color:var(--muted);">
              โหลดที่กระทำ vs กำลังที่ยอมให้
            </div>
            <div style="font-family:'Space Mono',monospace; font-size:1.1rem; margin-top:0.3rem;">
              {Q_applied:.1f} / {qa:.1f} kN/m²
            </div>
            <div style="margin-top:0.8rem;">
              <div style="background:var(--surface2); border-radius:8px; height:12px; overflow:hidden;">
                <div style="background:{'var(--green)' if ratio<=1 else ('var(--accent)' if ratio<=1.2 else 'var(--red)')};
                            width:{min(ratio*100, 100):.1f}%; height:100%; border-radius:8px;
                            transition: width 0.5s ease;"></div>
              </div>
              <div style="font-size:0.75rem; color:var(--muted); margin-top:0.3rem;">
                Utilization ratio: {ratio*100:.1f}%
              </div>
            </div>
          </div>
        </div>
        """, unsafe_allow_html=True)

        # Component Breakdown
        term1 = c * Nc * sc
        term2 = gamma * Df * Nq * sq
        term3 = 0.5 * gamma * B * Ng * sg
        st.markdown(f"""
        <div class="card">
          <div class="card-title">🔍 องค์ประกอบ qu</div>
          <div style="font-size:0.85rem; line-height:2;">
            <div style="display:flex; justify-content:space-between; border-bottom:1px solid var(--border); padding:0.3rem 0;">
              <span style="color:var(--muted);">c · Nc · sc</span>
              <span style="font-family:'Space Mono'; color:var(--blue);">{term1:.2f} kN/m²</span>
            </div>
            <div style="display:flex; justify-content:space-between; border-bottom:1px solid var(--border); padding:0.3rem 0;">
              <span style="color:var(--muted);">γ · Df · Nq · sq</span>
              <span style="font-family:'Space Mono'; color:var(--green);">{term2:.2f} kN/m²</span>
            </div>
            <div style="display:flex; justify-content:space-between; border-bottom:1px solid var(--border); padding:0.3rem 0;">
              <span style="color:var(--muted);">0.5 · γ · B · Nγ · sγ</span>
              <span style="font-family:'Space Mono'; color:var(--accent);">{term3:.2f} kN/m²</span>
            </div>
            <div style="display:flex; justify-content:space-between; padding:0.4rem 0; font-weight:700;">
              <span>qu รวม</span>
              <span style="font-family:'Space Mono'; color:var(--text);">{qu:.2f} kN/m²</span>
            </div>
          </div>
        </div>
        """, unsafe_allow_html=True)

# ════════════════════════════════════════════════════════════════════════
# TAB 2: Charts
# ════════════════════════════════════════════════════════════════════════
with tab2:
    c2a, c2b = st.columns(2)

    with c2a:
        # qu vs B chart
        B_range = np.linspace(0.5, 5.0, 50)
        qu_list = []
        for b in B_range:
            q, *_ = calculate_bearing_capacity(foundation_type, b, b if foundation_type != "Rectangular (สี่เหลี่ยมผืนผ้า)" else b * (L / B), Df, c, phi_deg, gamma, gamma_sub, water_table)
            qu_list.append(q)
        qa_list = [q / FS for q in qu_list]

        fig1 = go.Figure()
        fig1.add_trace(go.Scatter(x=B_range, y=qu_list, name="qu (Ultimate)",
                                  line=dict(color="#f0a500", width=2.5), fill="tozeroy",
                                  fillcolor="rgba(240,165,0,0.08)"))
        fig1.add_trace(go.Scatter(x=B_range, y=qa_list, name="qa (Allowable)",
                                  line=dict(color="#3fb950", width=2.5, dash="dash")))
        fig1.add_vline(x=B, line_color="#58a6ff", line_dash="dot", line_width=1.5,
                       annotation_text=f"B={B}m", annotation_font_color="#58a6ff")
        fig1.update_layout(
            title="กำลังรับแรงแบกทาน vs ความกว้างฐานราก",
            xaxis_title="B (m)", yaxis_title="q (kN/m²)",
            paper_bgcolor="#161b22", plot_bgcolor="#0d1117",
            font=dict(color="#e6edf3", family="Sarabun"),
            legend=dict(bgcolor="#21262d", bordercolor="#30363d"),
            xaxis=dict(gridcolor="#21262d"), yaxis=dict(gridcolor="#21262d"),
            margin=dict(t=50, b=40, l=50, r=20), height=350
        )
        st.plotly_chart(fig1, use_container_width=True)

    with c2b:
        # qu vs phi chart
        phi_range = np.arange(0, 46, 2)
        qu_phi = []
        for p in phi_range:
            q, *_ = calculate_bearing_capacity(foundation_type, B, L, Df, c, p, gamma, gamma_sub, water_table)
            qu_phi.append(q)

        fig2 = go.Figure()
        fig2.add_trace(go.Scatter(x=phi_range, y=qu_phi, name="qu",
                                  line=dict(color="#e05c00", width=2.5),
                                  fill="tozeroy", fillcolor="rgba(224,92,0,0.08)"))
        fig2.add_vline(x=phi_deg, line_color="#58a6ff", line_dash="dot",
                       annotation_text=f"φ={phi_deg}°", annotation_font_color="#58a6ff")
        fig2.update_layout(
            title="กำลังรับแรงแบกทาน vs มุมเสียดทาน",
            xaxis_title="φ (°)", yaxis_title="qu (kN/m²)",
            paper_bgcolor="#161b22", plot_bgcolor="#0d1117",
            font=dict(color="#e6edf3", family="Sarabun"),
            xaxis=dict(gridcolor="#21262d"), yaxis=dict(gridcolor="#21262d"),
            margin=dict(t=50, b=40, l=50, r=20), height=350
        )
        st.plotly_chart(fig2, use_container_width=True)

    # Pie chart - contribution
    term1 = c * Nc * sc
    term2 = gamma * Df * Nq * sq
    term3 = 0.5 * gamma * B * Ng * sg
    labels = ["c·Nc·sc (Cohesion)", "γ·Df·Nq·sq (Surcharge)", "0.5·γ·B·Nγ·sγ (Self-weight)"]
    values = [max(term1, 0), max(term2, 0), max(term3, 0)]

    fig3 = go.Figure(data=[go.Pie(
        labels=labels, values=values,
        hole=0.5,
        marker_colors=["#58a6ff", "#3fb950", "#f0a500"],
        textfont=dict(family="Sarabun")
    )])
    fig3.update_layout(
        title="สัดส่วนองค์ประกอบ qu",
        paper_bgcolor="#161b22", plot_bgcolor="#0d1117",
        font=dict(color="#e6edf3", family="Sarabun"),
        legend=dict(bgcolor="#21262d"),
        height=320, margin=dict(t=50, b=20)
    )
    st.plotly_chart(fig3, use_container_width=True)

# ════════════════════════════════════════════════════════════════════════
# TAB 3: Foundation Diagram
# ════════════════════════════════════════════════════════════════════════
with tab3:
    fig_d = go.Figure()

    # Soil layers
    fig_d.add_shape(type="rect", x0=-3, y0=-3, x1=3, y1=0,
                    fillcolor="rgba(139,101,60,0.3)", line=dict(color="#8b6540", width=0))
    fig_d.add_shape(type="rect", x0=-3, y0=-Df - 0.5, x1=3, y1=-Df,
                    fillcolor="rgba(139,101,60,0.5)", line=dict(color="#8b6540", width=0))

    # Ground surface
    fig_d.add_shape(type="line", x0=-3, y0=0, x1=3, y1=0,
                    line=dict(color="#8b949e", width=1.5, dash="dot"))

    # Foundation
    hw = B / 2
    fig_d.add_shape(type="rect", x0=-hw, y0=-Df, x1=hw, y1=-Df + 0.3,
                    fillcolor="#58a6ff", line=dict(color="#1f6feb", width=2))

    # Depth annotation
    fig_d.add_annotation(x=hw + 0.3, y=-Df / 2, text=f"Df = {Df}m",
                         showarrow=True, arrowhead=2, arrowcolor="#f0a500",
                         font=dict(color="#f0a500", size=13, family="Sarabun"))

    # Width annotation
    fig_d.add_annotation(x=0, y=-Df - 0.7, text=f"B = {B}m",
                         showarrow=False, font=dict(color="#58a6ff", size=13, family="Space Mono"))

    # Load arrow
    fig_d.add_annotation(x=0, y=1.2, ax=0, ay=0.2, text=f"Q = {Q_applied} kN/m²",
                         showarrow=True, arrowhead=3, arrowcolor="#f85149", arrowwidth=3,
                         font=dict(color="#f85149", size=13, family="Sarabun"))

    # Failure surface (simplified Terzaghi)
    import numpy as np
    theta = math.radians(45 + phi_deg / 2)
    xf = hw + Df / math.tan(theta) if math.tan(theta) > 0 else hw + 2
    xs_left  = [-hw, -hw, -xf]
    ys_left  = [0, -Df, -Df]
    xs_right = [ hw,  hw,  xf]
    ys_right = [0, -Df, -Df]

    fig_d.add_trace(go.Scatter(x=xs_left + xs_right[::-1], y=ys_left + ys_right[::-1],
                               fill="toself", fillcolor="rgba(248,81,73,0.08)",
                               line=dict(color="#f85149", width=1.5, dash="dash"),
                               name="Failure zone", showlegend=True))

    # Annotations
    fig_d.add_annotation(x=-2.5, y=-1.5,
                         text=f"γ = {gamma} kN/m³<br>c = {c} kPa<br>φ = {phi_deg}°",
                         showarrow=False, font=dict(color="#8b949e", size=11, family="Sarabun"),
                         align="left", bgcolor="rgba(22,27,34,0.8)", bordercolor="#30363d")

    fig_d.update_layout(
        title=dict(text=f"แผนภูมิฐานราก ({foundation_type})", font=dict(color="#e6edf3", size=16)),
        xaxis=dict(range=[-3.5, 3.5], showgrid=False, zeroline=False, showticklabels=False),
        yaxis=dict(range=[-3.5, 2.5], showgrid=False, zeroline=False, showticklabels=False,
                   scaleanchor="x", scaleratio=1),
        paper_bgcolor="#161b22", plot_bgcolor="#0d1117",
        font=dict(color="#e6edf3", family="Sarabun"),
        legend=dict(bgcolor="#21262d", bordercolor="#30363d"),
        height=500, margin=dict(t=50, b=20, l=20, r=20)
    )
    st.plotly_chart(fig_d, use_container_width=True)

# ════════════════════════════════════════════════════════════════════════
# TAB 4: Theory
# ════════════════════════════════════════════════════════════════════════
with tab4:
    st.markdown('<div class="card"><div class="card-title">📚 ทฤษฎี Terzaghi (1943)</div>', unsafe_allow_html=True)
    st.markdown("""
    **Karl von Terzaghi (1943)** เสนอสูตรกำลังรับแรงแบกทานสำหรับฐานรากตื้น โดยสมมติว่าดินใต้ฐานรากวิบัติแบบ General Shear Failure
    และพิจารณา 3 กลไกหลัก: แรงยึดเกาะ (Cohesion), น้ำหนักดินด้านข้าง (Surcharge) และน้ำหนักดินใต้ฐานราก (Self-weight)
    """)

    st.markdown('<div class="formula-block">', unsafe_allow_html=True)
    st.code("""
สูตรกำลังรับแรงแบกทาน (Ultimate Bearing Capacity):

  qu = c · Nc · sc  +  γ · Df · Nq · sq  +  0.5 · γ · B · Nγ · sγ

เมื่อ:
  c   = แรงยึดเกาะดิน (kN/m²)
  φ   = มุมเสียดทานภายใน (degree)
  γ   = น้ำหนักรวมของดิน (kN/m³)
  Df  = ความลึกฝังฐานราก (m)
  B   = ความกว้างฐานราก (m)
  Nc, Nq, Nγ = Bearing Capacity Factors
  sc, sq, sγ  = Shape Factors

Bearing Capacity Factors (Terzaghi):
  Nq = exp(2π(0.75 - φ/360)·tan φ) / [2·cos²(45 + φ/2)]
  Nc = (Nq - 1) / tan φ
  Nγ = (tan φ / 2) · (Kp / cos²φ - 1)   ;  Kp = tan²(45 + φ/2)

Shape Factors:
  Strip:      sc=1.0, sq=1.0, sγ=1.0
  Square:     sc=1.3, sq=1.0, sγ=0.8
  Circular:   sc=1.3, sq=1.0, sγ=0.6
  Rectangular: sc=1+0.3(B/L), sq=1.0, sγ=1-0.2(B/L)

กำลังรับแรงที่ยอมให้ (Allowable Bearing Capacity):
  qa = qu / FS   (FS = Factor of Safety, แนะนำ 2.5–3.0)
    """, language="text")
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

    # Summary table
    st.markdown(f"""
    <div class="card">
      <div class="card-title">📊 สรุปผลการคำนวณทั้งหมด</div>
      <table style="width:100%; border-collapse:collapse; font-size:0.88rem;">
        <tr style="border-bottom:1px solid var(--border);">
          <th style="text-align:left; color:var(--muted); padding:0.5rem 0;">พารามิเตอร์</th>
          <th style="text-align:right; color:var(--muted); padding:0.5rem 0;">ค่า</th>
          <th style="text-align:right; color:var(--muted); padding:0.5rem 0;">หน่วย</th>
        </tr>
        <tr style="border-bottom:1px solid var(--surface2);"><td style="padding:0.4rem 0; color:var(--muted);">รูปแบบฐานราก</td><td style="text-align:right;">{foundation_type}</td><td></td></tr>
        <tr style="border-bottom:1px solid var(--surface2);"><td style="padding:0.4rem 0; color:var(--muted);">B × L</td><td style="text-align:right; font-family:'Space Mono';">{B} × {L}</td><td style="text-align:right; color:var(--muted);">m</td></tr>
        <tr style="border-bottom:1px solid var(--surface2);"><td style="padding:0.4rem 0; color:var(--muted);">Df</td><td style="text-align:right; font-family:'Space Mono';">{Df}</td><td style="text-align:right; color:var(--muted);">m</td></tr>
        <tr style="border-bottom:1px solid var(--surface2);"><td style="padding:0.4rem 0; color:var(--muted);">c, φ, γ</td><td style="text-align:right; font-family:'Space Mono';">{c}, {phi_deg}°, {gamma}</td><td style="text-align:right; color:var(--muted);">kPa, °, kN/m³</td></tr>
        <tr style="border-bottom:1px solid var(--surface2);"><td style="padding:0.4rem 0; color:var(--muted);">Nc, Nq, Nγ</td><td style="text-align:right; font-family:'Space Mono';">{Nc:.2f}, {Nq:.2f}, {Ng:.2f}</td><td></td></tr>
        <tr style="border-bottom:1px solid var(--surface2);"><td style="padding:0.4rem 0; color:var(--accent); font-weight:600;">qu (Ultimate)</td><td style="text-align:right; font-family:'Space Mono'; color:var(--accent);">{qu:.2f}</td><td style="text-align:right; color:var(--muted);">kN/m²</td></tr>
        <tr style="border-bottom:1px solid var(--surface2);"><td style="padding:0.4rem 0; color:var(--green); font-weight:600;">qa (Allowable)</td><td style="text-align:right; font-family:'Space Mono'; color:var(--green);">{qa:.2f}</td><td style="text-align:right; color:var(--muted);">kN/m²</td></tr>
        <tr><td style="padding:0.4rem 0; color:var(--muted);">สถานะความปลอดภัย</td><td style="text-align:right;"><span class="badge {badge_class}">{status_text[2:]}</span></td><td></td></tr>
      </table>
    </div>
    """, unsafe_allow_html=True)

# ─── Footer ───────────────────────────────────────────────────────────────────
st.markdown("""
<div style="text-align:center; color:var(--muted); font-size:0.78rem; margin-top:3rem; padding-top:1rem; border-top:1px solid var(--border);">
  <span style="font-family:'Space Mono'; color:var(--accent);">GeoFound Pro</span> — 
  อ้างอิง: Terzaghi, K. (1943). <em>Theoretical Soil Mechanics</em>. John Wiley & Sons.<br>
  พัฒนาเพื่อการศึกษาและวิศวกรรมปฐพีกลศาสตร์
</div>
""", unsafe_allow_html=True)
