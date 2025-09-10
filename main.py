import streamlit as st
import login
from PIL import Image
import requests
from streamlit_option_menu import option_menu
import predict
import contact
import os 

st.set_page_config(
    page_title="Network Anomaly Detection System",
    layout="wide",
    page_icon="🛡️",
    initial_sidebar_state="expanded"
)

class MultiApp:
    def __init__(self):
        self.apps = []

    def run(self,):
        # Cybersecurity-themed CSS
        st.markdown("""
        <style>
        :root {
            --primary: #00ff41;
            --secondary: #008f24;
            --bg-dark: #0a0a0a;
            --bg-darker: #050505;
            --text-light: #f0f0f0;
            --card-bg: #111111;
            --card-border: #1a1a1a;
        }
        
        .stApp {
            background-color: var(--bg-dark);
            color: var(--text-light);
            background-image: 
                radial-gradient(circle at 15% 50%, rgba(0, 255, 65, 0.05) 0%, transparent 20%),
                radial-gradient(circle at 85% 30%, rgba(0, 255, 65, 0.05) 0%, transparent 20%),
                linear-gradient(to right, rgba(10, 10, 10, 0.9) 0%, rgba(10, 10, 10, 0.9) 100%);
        }
        
        .css-1d391kg, .stButton>button {
            background-color: var(--card-bg);
            color: var(--text-light);
            border: 1px solid var(--secondary);
            border-radius: 4px;
        }
        
        .stButton>button:hover {
            background-color: var(--secondary);
            color: var(--bg-dark);
            border: 1px solid var(--primary);
        }
        
        .css-1avcm0n {
            background-color: var(--bg-darker);
        }
        
        .css-1y4p8pa {
            max-width: 100%;
            padding: 2rem;
        }
        
        .css-1v3fvcr {
            color: var(--primary);
        }
        
        .css-1q8dd3e {
            color: var(--primary);
        }
        
        .css-12oz5g7 {
            flex: 1 1 0%;
            width: 100%;
            padding: 6rem 1rem 10rem;
            max-width: 1200px;
            margin: auto;
        }
        
        .block-container {
            padding-top: 2rem;
        }
        
        h1, h2, h3, h4, h5, h6 {
            color: var(--primary);
            font-family: 'Courier New', monospace;
            font-weight: 700;
        }
        
        .stSelectbox div div div {
            color: var(--bg-dark);
        }
        
        .stTextInput>div>div>input, .stTextInput>div>div>input:focus {
            background-color: var(--card-bg);
            color: var(--primary);
            border: 1px solid var(--secondary);
        }
        
        .stTextArea>div>div>textarea, .stTextArea>div>div>textarea:focus {
            background-color: var(--card-bg);
            color: var(--primary);
            border: 1px solid var(--secondary);
        }
        
        .css-1aumxhk {
            color: var(--primary);
            background-color: var(--card-bg);
            border: 1px solid var(--secondary);
        }
        
        .css-1aumxhk:focus {
            border: 1px solid var(--primary);
        }
        
        .metric-container {
            background-color: var(--card-bg);
            border: 1px solid var(--secondary);
            border-radius: 5px;
            padding: 15px;
            margin: 10px 0;
            box-shadow: 0 0 10px rgba(0, 255, 65, 0.1);
        }
        
        .cyber-header {
            font-family: 'Courier New', monospace;
            text-align: center;
            padding: 1rem;
            border-bottom: 1px solid var(--primary);
            margin-bottom: 2rem;
            position: relative;
            text-shadow: 0 0 5px var(--primary);
        }
        
        .cyber-header::after {
            content: "";
            position: absolute;
            bottom: -5px;
            left: 0;
            width: 100%;
            height: 1px;
            background: linear-gradient(90deg, transparent, var(--primary), transparent);
        }
        
        .cyber-card {
            background-color: var(--card-bg);
            border: 1px solid var(--card-border);
            border-radius: 4px;
            padding: 1.5rem;
            margin-bottom: 1rem;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        }
        
        .sidebar .sidebar-content {
            background-color: var(--bg-darker);
            background-image: linear-gradient(var(--bg-darker), var(--bg-dark));
        }
        
        .stAlert {
            background-color: rgba(0, 143, 36, 0.2);
            border: 1px solid var(--secondary);
        }
        
        /* Matrix rain animation for sidebar */
        @keyframes matrixRain {
            0% {
                background-position: 0 0, 0 0, 0 0;
            }
            100% {
                background-position: 0 500px, 0 1000px, 0 1500px;
            }
        }
        
        .css-1d391kg {
            background-image: 
                linear-gradient(rgba(0, 255, 65, 0.03) 1px, transparent 1px),
                linear-gradient(90deg, rgba(0, 255, 65, 0.03) 1px, transparent 1px),
                linear-gradient(rgba(0, 255, 65, 0.02) 1px, transparent 1px),
                linear-gradient(90deg, rgba(0, 255, 65, 0.02) 1px, transparent 1px);
            background-size: 100px 100px, 100px 100px, 20px 20px, 20px 20px;
            background-position: -2px -2px, -2px -2px, -1px -1px, -1px -1px;
            animation: matrixRain 30s infinite linear;
        }
        
        /* Terminal style text */
        .terminal-text {
            font-family: 'Courier New', monospace;
            color: var(--primary);
            background-color: rgba(0, 0, 0, 0.5);
            padding: 10px;
            border-radius: 4px;
            border: 1px solid var(--secondary);
            overflow-x: auto;
        }
        
        /* Glowing effect for important elements */
        .cyber-glow {
            box-shadow: 0 0 5px var(--primary), 0 0 10px var(--primary), 0 0 15px var(--secondary);
        }
        
        /* Custom option menu styling */
        [data-testid="stHorizontalBlock"] {
            background-color: var(--bg-darker);
            padding: 10px;
            border-radius: 4px;
            border: 1px solid var(--card-border);
        }
        
        /* Custom metric styling */
        [data-testid="stMetricValue"] {
            color: var(--primary);
            font-weight: bold;
        }
        
        /* Custom success message */
        .stSuccess {
            background-color: rgba(0, 143, 36, 0.2);
            border: 1px solid var(--secondary);
            color: var(--primary);
        }
        
        /* Custom warning message */
        .stWarning {
            background-color: rgba(255, 165, 0, 0.2);
            border: 1px solid orange;
            color: orange;
        }
        
        /* Custom error message */
        .stError {
            background-color: rgba(255, 0, 0, 0.2);
            border: 1px solid red;
            color: #ff5252;
        }
        
        /* Dataframe styling */
        .dataframe {
            background-color: var(--card-bg);
            color: var(--text-light);
        }
        
        .dataframe th {
            background-color: var(--secondary);
            color: var(--bg-dark);
            font-weight: bold;
        }
        
        .dataframe td {
            border: 1px solid var(--card-border);
        }
        
        /* File uploader styling */
        .stFileUploader > div > div {
            background-color: var(--card-bg);
            border: 1px dashed var(--secondary);
        }
        </style>
        """, unsafe_allow_html=True)

        # ---- LOAD ASSETS ----
        img_contact_form = Image.open("images/Learn-about-benefits-of-document-management-system-banner-1024x332.webp").resize((500, 430))

        # Header with cybersecurity theme
        st.markdown("""
        <div class="cyber-header">
            <h1>🛡️ NETWORK ANOMALY DETECTION SYSTEM</h1>
            <p>Advanced Threat Detection & Prevention</p>
        </div>
        """, unsafe_allow_html=True)
        
        with st.sidebar:
            st.markdown("""
            <div style="text-align: center; margin-bottom: 20px;">
                <h3>SECURITY CONSOLE</h3>
                <p>Monitoring & Analysis</p>
            </div>
            """, unsafe_allow_html=True)
            
            selected = option_menu(
                menu_title=None,
                options=["Home","Account", "Documents", "Model_Test", "Contact"],
                icons=["house","person-circle","files","file-check","person-rolodex"],
                menu_icon="cast",
                default_index=0,
                styles={
                    "container": {"padding": "0!important", "background-color": "#0a0a0a", "border": "1px solid #008f24"},
                    "icon": {"color": "#00ff41", "font-size": "18px"}, 
                    "nav-link": {"font-family": "Courier New", "font-size": "16px", "text-align": "left", "margin": "0px", "color": "#f0f0f0", "--hover-color": "#111111"},
                    "nav-link-selected": {"background-color": "#008f24", "color": "#0a0a0a", "font-weight": "bold"},
                }
            )

        if selected == "Home":
            with st.container():
                st.subheader("SECURE ACCESS INITIATED")
                st.write("#")
                st.markdown("""
                <div class="cyber-card">
                    <h3>Welcome to our Network Anomaly Detection System</h3>
                    <p>Advanced machine learning-powered security monitoring to detect and prevent network intrusions in real-time.</p>
                </div>
                """, unsafe_allow_html=True)
                
                st.write("---")
                
                # System status indicators
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.markdown("""
                    <div class="metric-container">
                        <h4>SYSTEM STATUS</h4>
                        <h2 style="color: #00ff41;">OPERATIONAL</h2>
                    </div>
                    """, unsafe_allow_html=True)
                
                with col2:
                    st.markdown("""
                    <div class="metric-container">
                        <h4>THREAT LEVEL</h4>
                        <h2 style="color: #00ff41;">LOW</h2>
                    </div>
                    """, unsafe_allow_html=True)
                
                with col3:
                    st.markdown("""
                    <div class="metric-container">
                        <h4>DETECTION RATE</h4>
                        <h2 style="color: #00ff41;">99.2%</h2>
                    </div>
                    """, unsafe_allow_html=True)
                
                # Replace Lottie animation with a cybersecurity image
                st.image("images/bg.jpg", width=300, caption="Network Security Monitoring Active")

        if selected == "Account":
            login.ma()

        if selected == "Documents":
            try:
                if login.get_session_id():
                    if st.session_state.logged_in:
                        st.header("SECURITY DOCUMENTATION")
                        st.write("##")
                        
                        # Abstract section
                        st.markdown("""
                        <div class="cyber-card">
                            <h3>ABSTRACT</h3>
                            <p>Network Security is a major challenge in the digital world. Intrusion is common in many applications and intruders are sophisticated enough to change their attack pattern very often.</p>
                            <p>To address this issue, the development of a model for the detection of network anomalies and intrusions. The approach utilizes the Borderline Synthetic Minority Over-Sampling Technique (SMOTE) along with Support Vector Machines (SVM) to enhance anomaly detection capabilities. By intelligently oversampling the minority class using SMOTE and training SVM, the proposed model exhibits a robust defence mechanism against network intruders. The utilization of these advanced techniques aims to augment the accuracy and efficiency of anomaly detection, minimizing false positives and ensuring prompt response to genuine threats.</p>
                            <p>The results obtained from this study add to the ongoing efforts to secure data in the digital age, by combining SMOTE and SVM for network intrusion detection.</p>
                        </div>
                        """, unsafe_allow_html=True)
                        
                        st.write("---")
                        
                        # Project Overview
                        st.subheader("SYSTEM OVERVIEW")
                        st.write("##")
                        image_column, text_column = st.columns((1, 2))
                        with image_column:
                            st.image(img_contact_form)
                        with text_column:
                            st.markdown("""
                            <div class="cyber-card">
                                <h4>ANOMALY DETECTION SYSTEM</h4>
                                <p>Anomaly detection identifies unusual patterns or behaviors in data that may indicate critical issues like system failures, security breaches, or fraud.</p>
                                <p>Given the vast amounts of data generated, manual detection is impractical.</p>
                                <p>Using machine learning, statistical model approaches automates the identification of outliers, making it efficient across industries—from detecting software bugs to spotting fraud in finance and identifying network intrusions. This proactive approach improves system performance, security, and reliability.</p>
                            </div>
                            """, unsafe_allow_html=True)
                    else:
                        st.warning("🔒 Authentication required. Please login to access this page.")
            except:
                st.warning("🔒 Authentication required. Please login to access this page.")

        if selected == "Model_Test":
            try:
                if login.get_session_id():
                    if st.session_state.logged_in:
                        st.markdown("""
                        <div class="cyber-card">
                            <h3>THREAT DETECTION MODULE</h3>
                            <p>Upload network traffic data for analysis and anomaly detection.</p>
                        </div>
                        """, unsafe_allow_html=True)
                        predict.testing_csv()
                    else:
                        st.warning("🔒 Authentication required. Please login to access this page.")
            except Exception as e:
                st.error(f"Application error: {str(e)}")

        if selected == "Contact":
            try:
                if login.get_session_id():
                    if st.session_state.logged_in:
                        st.markdown("""
                        <div class="cyber-card">
                            <h3>SECURITY SUPPORT CHANNEL</h3>
                            <p>Contact our security team for assistance or to report incidents.</p>
                        </div>
                        """, unsafe_allow_html=True)
                        contact.cont()
                    else:
                        st.warning("🔒 Authentication required. Please login to access this page.")
            except:
                st.warning("🔒 Authentication required. Please login to access this page.")

my_app = MultiApp()
my_app.run()