import streamlit as st
import pandas as pd

st.set_page_config(page_title="DataWise AI", page_icon="📊")

st.title("DataWise AI")
st.subheader("مساعد تحليل بيانات المشاريع")

st.write("ارفعي ملف مبيعاتك لنبدأ بتحليل بيانات مشروعك.")

uploaded_file = st.file_uploader("اختاري ملف المبيعات CSV", type=["csv"])

if uploaded_file is not None:
    data = pd.read_csv(uploaded_file)
    st.success("تم رفع الملف بنجاح!")
    st.subheader("بيانات المبيعات")
    st.dataframe(data)
    st.write("عدد الصفوف:", len(data))
    st.write("عدد الأعمدة:", len(data.columns))
