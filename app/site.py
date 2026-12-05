import streamlit as st
import joblib
import pandas as pd
from pathlib import Path

st.set_page_config(
    page_title="Student's Depression Detection System with Machine Learning",
    page_icon="img/logo.png"
)

# Import model
BASE_DIR = Path(__file__).resolve().parent.parent  # folder root repo
model_path = BASE_DIR / "model" / "depression_pipeline_tree_model.pkl"
depression_model_pipe = joblib.load(model_path)

# Title
st.image(
    image='img/banner2.png'
)
st.title("College Student's Depression Detection System")
st.subheader('Supported with Machine Learning')
st.divider()

st.subheader('Input Your Data Below')

st.write('**A. Personal Data**')
# Nama Student
name = st.text_input(
    label='Your Full Name',
    max_chars=50,
    value='',
    placeholder='Type your full name...'
).strip()

# Gender
gender = st.selectbox(
    label='Your Gender',
    options=['Male', 'Female'],
    index=None,
    placeholder='Select your gender...'
)

# Age
age = st.number_input(
    label='Age (year)',
    min_value=15,
    max_value=50,
    value=None,
    placeholder='Type your age...'
)

st.divider()
st.write('**B. Social Background**')

# Family Background
fam_bg = st.selectbox(
    label='Family Background',
    options=['Lower Middle class', 'Middle class', 'Rich class'],
    index=None,
    placeholder='Select your family background...'
)

# Relationship Status
relship_statues = st.selectbox(
    label='Relationship Statues',
    options=['Single', 'In a Relationship', 'Complicated'],
    index=None,
    placeholder='Select your relationship status'
)

# Marital Statues
marital = st.selectbox(
    label='Marital Statues',
    options=['Unmarried', 'Married', 'Separated'],
    index=None,
    placeholder='Select your marital statues...'
)

# Living Style
living_style = st.selectbox(
    label='Living Style',
    options=['Bachelor', 'Family'],
    index=None,
    placeholder='Select your living style...'
)

# Friend circle
friends = st.selectbox(
    label='Friend Circle',
    options=['Yes', 'No'],
    index=None,
    placeholder='Select your friend circle...'
)

st.divider()

st.write('**C. Education Background**')
# Current Semester
curr_smt = st.number_input(
    label='Current Semester',
    min_value=0,
    max_value=13,
    value=None,
    placeholder='Type your current semester...'
)

# CGPA
curr_gpa = st.number_input(
    label='Current GPA',
    min_value=1.00,
    max_value=4.00,
    value=None,
    placeholder='Type your current GPA (exp: 3.76)...'
    
)

st.divider()

st.write('**D. Spending Background per-Month ($)**')
cost_without_study = st.number_input(
    label='Spending Cost without Study',
    min_value=0,
    value=None,
    placeholder='Your spending cost without study (exp: 35000)...'
)

st.divider()

st.write('**E. Medical Background**')
# Health Condition
healthness = st.selectbox(
    label='Health Condition',
    options=['Normal', 'Abnormal', 'Critical', 'Good'],
    index=None,
    placeholder='Select your health condition...'
)

st.divider()

# Main System Machine Learning

@st.dialog("Your Prediction Results")
def show_details(item, img, messege):
    st.write(item)
    st.image(img)
    st.divider()
    st.write('**Messege for you:**')
    st.write(messege)

if st.button('Predict Now'):
    data_df = pd.DataFrame([{
        'Gender': gender,
        'Age': age,
        'Family_background': fam_bg,
        'Relationship_status': relship_statues,
        'Marital_status': marital,
        'Living_style': living_style,
        'Current_semester': curr_smt,
        'CGPA': curr_gpa,
        'friend_circle': friends,
        'Health_condition': healthness,
        'Cost_without_study': cost_without_study
    }])

    # prediction
    prediction = depression_model_pipe.predict(data_df)
    result = prediction[0]
    st.success(f'Prediction Succes')

    dep = "It's okay not to be okay. Kamu tidak harus menghadapi semuanya sendirian, jangan ragu untuk bercerita kepada orang yang kamu percaya atau mencari bantuan profesional. Ingat, kamu berharga, dan selalu ada harapan untuk merasa lebih baik."
    no_dep = "Teruslah menjaga dirimu dan kesehatan mentalmu. Jangan lupa, kamu tetap berhak untuk beristirahat, bercerita, dan mencari dukungan ketika keadaan terasa berat. Keep smiling, you deserve happiness!"
    if result == 1:
        show_details('⚠️ Predicted **DEPRESSED**', 'img/depression.png', dep)
    elif result == 0:
        show_details('✅ Predicted **NOT DEPRESSED**', 'img/no_depression.png', no_dep)
    else:
        st.write('😢 Oops! Something must wrong 0_0')


