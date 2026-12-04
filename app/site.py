import streamlit as st
import skops.io as sio
import pandas as pd

st.set_page_config(
    page_title="Student's Depression Detection System with Machine Learning",
    page_icon="img/logo.png"
)

# Import model
depression_model = sio.load(r"model\depression_pipeline.skops")

# Title
st.image(
    image='img/banner2.png'
)
st.title("Student's Depression Detection System")
st.subheader('Supported with Machine Learning')
st.divider()

# Minta Inputan
# """
# List Inputan
# cat_col_OHE = ['Gender', 'Relationship_status', 'Marital_status', 'Living_style', 'friend_circle', 'Home_division']
# cat_col_ORD = ['Health_condition', 'Family_background']
# num_col = ['Age', 'Current_semester', 'CGPA', 'Cost_without_study']

# """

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

# Home Division
home_div = st.selectbox(
    label='Home Division',
    options=['Khulna', 'Dhaka', 'Barisal', 'Mymensingh', 'Rajshahi', 'Chittagong', 'Sylhet',
 'Rangpur'],
 index=None,
 placeholder='Select your home division...'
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

st.write('**C. Medical Background**')
# Health Condition
healthness = st.selectbox(
    label='Health Condition',
    options=['Normal', 'Abnormal', 'Critical', 'Good'],
    index=None,
    placeholder='Select your health condition...'
)

st.divider()
