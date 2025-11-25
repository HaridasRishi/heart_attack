
import streamlit as st
import pandas as pd
import io, os, pickle, traceback
from utils import header, info_card

st.set_page_config(page_title='Predict', layout='wide')

header('Predict', 'Upload data or enter inputs manually to get predictions.')

col1, col2 = st.columns([2,1])

with col1:
    st.subheader('Data input')
    uploaded = st.file_uploader('Upload CSV file with rows to predict', type=['csv'])
    if uploaded is not None:
        try:
            df = pd.read_csv(uploaded)
            st.success(f'Loaded CSV with {len(df)} rows and {len(df.columns)} columns.')
            st.dataframe(df.head(10))
        except Exception as e:
            st.error('Failed to read CSV: ' + str(e))
    else:
        st.info('Or use the manual input form on the right.')

    st.markdown('---')
    st.subheader('Batch prediction (file)')
    model_path = st.text_input('If you have a model file in the repo (e.g. model.pkl), provide its path:', value='model.pkl')
    run_batch = st.button('Run batch prediction on uploaded CSV')
    if run_batch:
        if uploaded is None:
            st.error('Please upload a CSV first.')
        else:
            try:
                # Try to load model if available
                if os.path.exists(model_path):
                    with open(model_path, 'rb') as f:
                        model = pickle.load(f)
                    st.success('Loaded model: ' + str(type(model)))
                    # Attempt pandas predict
                    if hasattr(model, 'predict'):
                        preds = model.predict(df.select_dtypes(include='number').fillna(0))
                        df['prediction'] = preds
                        st.dataframe(df.head(20))
                        st.success('Batch prediction complete.')
                    else:
                        st.warning('Model has no `predict` method.')
                else:
                    st.warning('Model file not found at path: ' + model_path)
            except Exception as e:
                st.error('Batch prediction failed: ' + str(e))
                st.text(traceback.format_exc())

with col2:
    st.subheader('Manual input')
    st.markdown('Enter feature values and click **Predict**.')
    with st.form('manual_form'):
        # Example inputs (auto-detected numeric cols from original app are unknown here)
        f1 = st.number_input('Feature 1', value=0.0)
        f2 = st.number_input('Feature 2', value=0.0)
        f3 = st.number_input('Feature 3', value=0.0)
        submit = st.form_submit_button('Predict')
    if submit:
        # Try to load model
        try:
            if os.path.exists('model.pkl'):
                with open('model.pkl','rb') as f:
                    model = pickle.load(f)
                if hasattr(model,'predict'):
                    import numpy as np
                    X = np.array([[f1,f2,f3]])
                    pred = model.predict(X)
                    st.success(f'Prediction: {pred}')
                else:
                    st.warning('Loaded model has no predict method.')
            else:
                st.info('No model.pkl found. Showing a mock prediction.')
                st.metric('Predicted', round((f1+f2+f3)/3,3))
        except Exception as e:
            st.error('Prediction failed: ' + str(e))

st.markdown('\n---\n')
st.info('If you want the original app logic to be integrated here, the original file has been copied to `app_original.py`. Open it and let me know which functions to call.')
