import streamlit as st
from utils.ui import apply_theme, hero, metric_card

st.set_page_config(
    page_title="MediNexa AI | Healthcare Intelligence",
    page_icon="✚",
    layout="wide",
    initial_sidebar_state="expanded",
)

apply_theme()

with st.sidebar:
    st.markdown("<div class='brand-mark'>✚</div>", unsafe_allow_html=True)
    st.markdown("## MediNexa AI")
    st.caption("Healthcare Intelligence Platform")
    st.divider()
    st.markdown("**NAVIGATION**")
    st.page_link("app.py", label="Overview", icon="🏠")
    st.page_link("pages/1_Patient_Segmentation.py", label="Patient Segmentation", icon="👥")
    st.page_link("pages/2_Patient_Priority.py", label="Patient Priority", icon="🚦")
    st.page_link("pages/3_Disease_Prediction.py", label="Disease Prediction", icon="🧬")
    st.page_link("pages/4_Bed_Occupancy.py", label="Bed Occupancy", icon="🛏️")
    st.page_link("pages/5_Batch_Analysis.py", label="Batch Analysis", icon="📊")
    st.page_link("pages/7_Heart_Disease.py", label="Heart Disease Prediction", icon="❤️")
    st.page_link("pages/8_Diabetes_Prediction.py", label="Diabetes Prediction", icon="🩸")
    st.page_link("pages/6_About.py", label="About MediNexa", icon="ℹ️")
    st.divider()
    st.markdown("<div class='sidebar-status'><span class='pulse'></span> 2 models available<br><small>More modules are being prepared</small></div>", unsafe_allow_html=True)

hero(
    eyebrow="AI-POWERED HEALTHCARE ANALYTICS",
    title="Smarter insights.<br><span>Better-informed care.</span>",
    subtitle="An academic healthcare data science platform for exploring patient segments, classifying patient priority, and extending analytics as new models become available.",
    tag="MEDINEXA AI"
)

st.markdown("<div class='section-kicker'>PLATFORM OVERVIEW</div>", unsafe_allow_html=True)
st.markdown("## Your healthcare intelligence workspace")
st.markdown("Explore the currently integrated machine-learning modules or preview the upcoming capabilities.")

c1, c2, c3, c4 = st.columns(4)
with c1: metric_card("04", "Active ML models", "Ready for predictions", "✦")
with c2: metric_card("00", "Upcoming modules", "Disease & bed occupancy", "＋")
with c3: metric_card("09", "Segmentation inputs", "Patient profile features", "◎")
with c4: metric_card("04", "Priority classes", "Red · Orange · Yellow · Green", "◈")

st.markdown("<div class='section-kicker'>AVAILABLE MODULES</div>", unsafe_allow_html=True)
a,b = st.columns(2)
with a:
    st.markdown("""
    <div class="module-card active">
      <div class="module-top"><span class="module-icon">👥</span><span class="status active-status">● ACTIVE</span></div>
      <h3>Patient Segmentation</h3>
      <p>Group patient profiles into two data-driven segments using the saved K-Means pipeline.</p>
      <div class="module-foot">K-MEANS CLUSTERING · 2 SEGMENTS</div>
    </div>""", unsafe_allow_html=True)
    st.page_link("pages/1_Patient_Segmentation.py", label="Open Patient Segmentation →")
with b:
    st.markdown("""
    <div class="module-card active">
      <div class="module-top"><span class="module-icon">🚦</span><span class="status active-status">● ACTIVE</span></div>
      <h3>Patient Priority</h3>
      <p>Classify patient priority into Red, Orange, Yellow, or Green using the saved Decision Tree pipeline.</p>
      <div class="module-foot">DECISION TREE · 4 CLASSES</div>
    </div>""", unsafe_allow_html=True)
    st.page_link("pages/2_Patient_Priority.py", label="Open Patient Priority →")

st.markdown("<div class='section-kicker'>MORE MODULES</div>", unsafe_allow_html=True)
a,b = st.columns(2)
with a:
    st.markdown("""
    <div class="module-card coming">
      <div class="module-top"><span class="module-icon">🧬</span><span class="status soon-status">COMING SOON</span></div>
      <h3>Disease Prediction</h3>
      <p>Heart disease and diabetes prediction forms connected to saved classification models.</p>
      <div class="module-foot">HEART + DIABETES MODELS CONNECTED</div>
    </div>""", unsafe_allow_html=True)
with b:
    st.markdown("""
    <div class="module-card coming">
      <div class="module-top"><span class="module-icon">🛏️</span><span class="status soon-status">COMING SOON</span></div>
      <h3>Bed Occupancy & Resource Planning</h3>
      <p>Explore saved 1-, 3-, and 6-month hospital-area occupancy forecasts and historical trends.</p>
      <div class="module-foot">BED OCCUPANCY FORECASTS CONNECTED</div>
    </div>""", unsafe_allow_html=True)

st.markdown("""
<div class="notice">
  <strong>Academic prototype notice</strong>
  <span>This application is a student data science project. Predictions are exploratory model outputs and must not be used for diagnosis, emergency triage, or treatment decisions.</span>
</div>
""", unsafe_allow_html=True)
