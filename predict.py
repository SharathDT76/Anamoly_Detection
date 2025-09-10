import numpy as np
import pandas as pd
import pickle
import streamlit as st
from sklearn.preprocessing import MinMaxScaler
from sklearn.impute import SimpleImputer
import datetime
import time
import re

def preprocess_and_predict(model, new_data):
    new_data_clean = new_data.replace([np.inf, -np.inf], np.nan).dropna()
    new_data_clean = new_data_clean.dropna()

    scaler = MinMaxScaler()
    imputer = SimpleImputer(strategy='mean')

    # Fit the imputer and scaler to the data
    imputed_data = imputer.fit_transform(new_data_clean)
    scaler.fit(imputed_data)
    X_new_selected_scaled = scaler.transform(imputed_data)
    y_pred_new = model.predict(X_new_selected_scaled)
    return y_pred_new, new_data_clean

def show_streamlit_alert(abnormal_count, normal_count):
    """Show alert using Streamlit components instead of tkinter"""
    if abnormal_count > 0:
        # Create a prominent warning for anomalies
        st.error(f"🚨 INTRUSION ALERT: {abnormal_count} suspicious activities detected!")
        
        # Show countdown for investigation
        warning_placeholder = st.empty()
        for i in range(3, 0, -1):
            warning_placeholder.warning(f"Please investigate immediately! Auto-refresh in {i} seconds...")
            time.sleep(1)
        warning_placeholder.empty()
    else:
        st.success(f"✅ Network traffic is normal. {normal_count} normal activities detected.")
        st.balloons()

def testing_csv():
    st.subheader('IDS Prediction Model')
    
    try:
        # loading the saved model
        loaded_model = pickle.load(open('_14_model.sav', 'rb'))
    except Exception as e:
        st.error(f"Error loading model: {e}")
        return
    
    uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])
    
    if uploaded_file is not None:
        try:
            new_data = pd.read_csv(uploaded_file)
            st.success(f"✅ File uploaded successfully: {uploaded_file.name} ({len(new_data)} rows)")
            
            # Show loading spinner while processing
            with st.spinner('Analyzing network traffic for anomalies...'):
                predictions, cleaned_data = preprocess_and_predict(loaded_model, new_data)
            
            # Convert predictions to string for consistent handling
            predictions_str = [str(p).strip() for p in predictions]
            
            # Debug: Check what values the model returns
            st.write("🔍 Debug: Unique prediction values:", np.unique(predictions_str))
            
            # Handle different spellings of Normal/Abnormal
            normal_count = 0
            abnormal_count = 0
            prediction_labels = []
            
            for p in predictions_str:
                p_lower = p.lower()
                if p_lower == 'normal':
                    normal_count += 1
                    prediction_labels.append('Normal')
                elif p_lower in ['abnormal', 'anormal']:
                    abnormal_count += 1
                    prediction_labels.append('Abnormal')
                else:
                    # Try to handle numeric predictions
                    try:
                        p_num = float(p)
                        if p_num == 0:
                            normal_count += 1
                            prediction_labels.append('Normal')
                        else:
                            abnormal_count += 1
                            prediction_labels.append('Abnormal')
                    except:
                        # Default to abnormal for unknown values
                        abnormal_count += 1
                        prediction_labels.append('Abnormal')
            
            # Display results
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("📊 Total Activities", len(predictions))
            with col2:
                st.metric("✅ Normal Activities", normal_count, 
                         delta=f"{normal_count/len(predictions)*100:.1f}%" if len(predictions) > 0 else "0%")
            with col3:
                st.metric("🚨 Abnormal Activities", abnormal_count, 
                         delta=f"{abnormal_count/len(predictions)*100:.1f}%" if len(predictions) > 0 else "0%",
                         delta_color="inverse")
            
            # Show detailed results with line numbers
            st.subheader("Detailed Results")
            
            # Create a DataFrame with line numbers and predictions
            results_df = pd.DataFrame({
                'Line Number': range(1, len(predictions) + 1),
                'Prediction': prediction_labels,
                'Timestamp': datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            })
            
            # Add original data columns (limited to avoid too wide table)
            max_columns = min(5, len(cleaned_data.columns))
            for i in range(max_columns):
                col = cleaned_data.columns[i]
                results_df[col] = cleaned_data[col].values
            
            # Display the results with highlighting
            def highlight_row(row):
                if row['Prediction'] == 'Abnormal':
                    return ['background-color: #ffcdd2'] * len(row)
                else:
                    return ['background-color: #c8e6c9'] * len(row)
            
            st.dataframe(
                results_df.style.apply(highlight_row, axis=1)
            )
            
            # Show summary
            st.subheader("Summary")
            if abnormal_count > 0:
                abnormal_lines = results_df[results_df['Prediction'] == 'Abnormal']['Line Number'].tolist()
                if len(abnormal_lines) > 10:
                    st.error(f"⚠️ Found {abnormal_count} abnormal activities in lines: {', '.join(map(str, abnormal_lines[:10]))}... (and {len(abnormal_lines)-10} more)")
                else:
                    st.error(f"⚠️ Found {abnormal_count} abnormal activities in lines: {', '.join(map(str, abnormal_lines))}")
            
            if normal_count > 0:
                normal_lines = results_df[results_df['Prediction'] == 'Normal']['Line Number'].tolist()
                if len(normal_lines) > 10:
                    st.success(f"✅ Found {normal_count} normal activities in lines: {', '.join(map(str, normal_lines[:10]))}... (and {len(normal_lines)-10} more)")
                else:
                    st.success(f"✅ Found {normal_count} normal activities in lines: {', '.join(map(str, normal_lines))}")
            
            # Show alert
            show_streamlit_alert(abnormal_count, normal_count)
                    
        except Exception as e:
            st.error(f"Error processing file: {e}")