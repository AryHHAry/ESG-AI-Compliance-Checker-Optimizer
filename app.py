import streamlit as st
import pandas as pd
import numpy as np
import time
import matplotlib.pyplot as plt

# Page Configuration - MUST BE FIRST
st.set_page_config(
    page_title="ESG AI Compliance Checker Optimizer",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Import Utilities
from utils import esg_logic
from utils import quantum_sim
from utils import optimization
from utils import report_gen

# --- UI & Styling ---
def local_css(file_name):
    st.markdown("""
        <style>
        .main { background-color: #f8f9fa; }
        .stButton>button {
            width: 100%;
            background-color: #004d99;
            color: white;
            border-radius: 8px;
            font-weight: bold;
            transition: all 0.3s ease;
        }
        .stButton>button:hover { background-color: #003366; box-shadow: 0 4px 6px rgba(0,0,0,0.2); transform: translateY(-1px); }
        .metric-card {
            background-color: white;
            padding: 15px;
            border-radius: 10px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.05);
            text-align: center;
        }
        .header-vision {
            font-size: 1.1rem;
            color: #666;
            font-style: italic;
            margin-bottom: 25px;
            border-left: 5px solid #00ce7c;
            padding-left: 15px;
            background-color: #e6fffa;
            padding: 15px;
            border-radius: 0 10px 10px 0;
        }
        .footer {
            margin-top: 60px;
            padding-top: 20px;
            border-top: 1px solid #ddd;
            text-align: center;
            font-size: 0.85rem;
            color: #888;
        }
        h1, h2, h3 { color: #2c3e50; }
        </style>
    """, unsafe_allow_html=True)

local_css("style.css")

# --- Sidebar Inputs ---
st.sidebar.title("🔧 Configuration")
st.sidebar.info("System Ready: Quantum Sim Loaded")
st.sidebar.markdown("---")

business_name = st.sidebar.text_input("Nama Bisnis / User", "My Business")
date_input = st.sidebar.date_input("Tanggal", pd.to_datetime("today"))
scope_esg = st.sidebar.selectbox("Scope ESG", ["All", "Environment", "Social", "Governance"])
quantum_depth = st.sidebar.slider("Quantum Depth (Simulation)", 1, 8, 4, help="Calculational depth for multiverse entanglement.")
industry_type = st.sidebar.selectbox("Tipe Industri", ["Technology", "Retail", "Manufacturing", "Finance", "Energy"])
language = st.sidebar.radio("Bahasa", ["Indonesia", "English"])

if language == "Indonesia":
    lbl_warning = "⚠️ **Disclaimer**: Estimasi kasar, bukan pengganti audit profesional. Konsultasi etika direkomendasikan."
else:
    lbl_warning = "⚠️ **Disclaimer**: Rough estimate, not a substitute for professional audit. Ethical consultation recommended."

st.sidebar.warning(lbl_warning)

# --- Main Page ---
st.title("🌿 ESG AI Compliance Checker Optimizer")
st.markdown('<div class="header-vision">Tools ini bertujuan membangun micro SaaS ESG AI Compliance Checker untuk Indonesia, membantu SMB optimasi compliance ESG via AI etis/quantum-inspired, dengan humane dampak sosial untuk regulasi 2026 dan scale ke enterprise.</div>', unsafe_allow_html=True)

# --- Tabs ---
tab1, tab2, tab3, tab4, tab5 = st.tabs(["📊 Dashboard", "🌌 Quantum Sim", "⚙️ Optimization", "📝 Reports", "ℹ️ About"])

# --- Session State ---
if 'esg_results' not in st.session_state:
    st.session_state.esg_results = None
if 'sim_results' not in st.session_state:
    st.session_state.sim_results = None
if 'opt_results' not in st.session_state:
    st.session_state.opt_results = None

# --- TAB 1: DASHBOARD ---
with tab1:
    st.header(f"Performance Overview: {business_name}")
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("Data Input")
        with st.form("input_form"):
            revenue = st.number_input("Annual Revenue (IDR M)", min_value=0.1, value=100.0)
            employees = st.number_input("Num Employees", min_value=1, value=50)
            emissions = st.number_input("CO2 Emissions (Tons/Year)", min_value=0.0, value=120.5)
            policy_file = st.file_uploader("Upload Policy (Mock Audit)", type=['txt', 'pdf'])
            submitted = st.form_submit_button("🚀 Run Analysis")
            
        if submitted:
            with st.spinner("Processing Quantum Logic & Scoring..."):
                time.sleep(1.5) # UX Delay
                # 1. Calc Score
                scores = esg_logic.calculate_esg_score(emissions, revenue, employees, industry_type, scope_esg)
                # 2. Benchmark
                bench = esg_logic.get_industry_benchmark(industry_type)
                gap = esg_logic.calculate_gap(scores['total'], bench)
                
                st.session_state.esg_results = {
                    "scores": scores,
                    "benchmark": bench,
                    "gap": gap
                }
                st.success("Analysis Complete!")
    
    with col2:
        if st.session_state.esg_results:
            res = st.session_state.esg_results
            sc = res['scores']
            
            # Metrics
            c1, c2, c3, c4 = st.columns(4)
            c1.metric("Total Compliance", f"{sc['total']}%", f"{res['gap']}% vs Ind", delta_color="normal")
            c2.metric("Environment", f"{sc['env']}%")
            c3.metric("Social", f"{sc['soc']}%")
            c4.metric("Governance", f"{sc['gov']}%")
            
            st.divider()
            
            # Chart
            chart_data = pd.DataFrame({
                'Category': ['Environment', 'Social', 'Governance', 'Total'],
                'Score': [sc['env'], sc['soc'], sc['gov'], sc['total']],
                'Benchmark': [res['benchmark']] * 4
            })
            st.bar_chart(chart_data.set_index('Category'))
            
            if res['gap'] < -10:
                st.error(f"🚨 Critical Gap Detected! You are {abs(res['gap'])}% below industry standard.")
            elif res['gap'] < 0:
                st.warning(f"⚠️ Slight Gap. Optimization recommended.")
            else:
                st.balloons()
                st.success("✅ Excellent! You are leading the industry.")

# --- TAB 2: SIMULATION ---
with tab2:
    st.header("🌌 Quantum-Inspired Multiverse Simulation")
    st.write("Simulates potential future scenarios based on probabilistic branching (PennyLane).")
    
    if st.button("🔮 Run Multiverse Prediction"):
        with st.spinner(f"Entangling {quantum_depth} layers..."):
            probs = quantum_sim.run_simulation(quantum_depth)
            st.session_state.sim_results = probs
            st.success("Simulation Converged.")
            
    if st.session_state.sim_results:
        sc1, sc2 = st.columns([1, 1])
        with sc1:
            st.subheader("Scenario Probabilities")
            prob_df = pd.DataFrame(list(st.session_state.sim_results.items()), columns=["Scenario", "Probability"])
            st.dataframe(prob_df, use_container_width=True)
            st.caption("Higher probability indicates the most likely outcome given current 'Quantum Depth' complexity.")
            
        with sc2:
            st.subheader("Branching Graph")
            # Generate and plot graph
            G = quantum_sim.generate_multiverse_graph(quantum_depth)
            fig = quantum_sim.plot_multiverse_graph(G)
            st.pyplot(fig)

# --- TAB 3: OPTIMIZATION ---
with tab3:
    st.header("⚙️ Impact Maximizer (PuLP)")
    st.write("Constraints-based optimization to allocate resources effectively.")
    
    budget = st.slider("Budget Available (IDR Million)", 10, 200, 50)
    
    if st.button("💡 Optimize Actions"):
        opt = optimization.optimize_actions(budget)
        st.session_state.opt_results = opt
        
    if st.session_state.opt_results:
        res = st.session_state.opt_results
        if res['status'] == 'Optimal':
            st.success(f"Optimal Plan Found! (Impact Score: {res['optimized_impact']})")
            st.warning(f"Total Cost: {res['total_cost']} Million IDR")
            
            st.subheader("Recommended Actions:")
            for action in res['selected_actions']:
                st.write(f"- ✅ **{action}**")
        else:
            st.error("Could not find optimal solution. Try increasing budget.")

# --- TAB 4: REPORTS ---
with tab4:
    st.header("📝 Reports & Exports")
    
    if st.session_state.esg_results and st.session_state.opt_results:
        st.write("Consolidated report ready for generation.")
        
        if st.button("📄 Generate Report (PDF)"):
            pdf_bytes = report_gen.generate_pdf_report(
                business_name,
                st.session_state.esg_results['scores'],
                {"gap": st.session_state.esg_results['gap'], "industry_avg": st.session_state.esg_results['benchmark']},
                st.session_state.opt_results['selected_actions']
            )
            
            st.download_button(
                label="Download Report PDF",
                data=pdf_bytes,
                file_name=f"ESG_Report_{business_name}.pdf",
                mime="application/pdf"
            )
            
            # CSV Option
            csv_data = pd.DataFrame([st.session_state.esg_results['scores']]).to_csv(index=False).encode('utf-8')
            st.download_button("Download Data CSV", csv_data, "esg_data.csv", "text/csv")
            
    else:
        st.info("Please run both the 'Dashboard' analysis and 'Optimization' to generate a full report.")

# --- TAB 5: ABOUT ---
with tab5:
    st.markdown("### Vision")
    st.write("Tools ini bertujuan membangun micro SaaS ESG AI Compliance Checker untuk Indonesia, membantu SMB optimasi compliance ESG via AI etis/quantum-inspired, dengan humane dampak sosial untuk regulasi 2026 dan scale ke enterprise.")
    st.write("Author: Ary HH")

# --- Footer ---
st.markdown("---")
st.markdown('<div class="footer">Created by Ary HH (aryhharyanto@proton.me) – Untuk ESG AI compliance checker optimizer Indonesia</div>', unsafe_allow_html=True)
