import streamlit as st
import pandas as pd

st.set_page_config(
page_title="DataWise AI",
page_icon="📊",
layout="wide"
)

st.title("📊 DataWise AI")

st.subheader("مساعدك الذكي لتحليل بيانات مشروعك التجاري")

st.write("""
أهلاً بك في DataWise AI 👋

ارفع ملف مبيعاتك للحصول على تحليل يساعدك
على فهم أداء مشروعك التجاري.
""")

st.divider()

st.header("📁 تحليل بيانات المبيعات")

uploaded_file = st.file_uploader(
"ارفع ملف المبيعات",
type=["csv", "xlsx"]
)

if uploaded_file is not None:
try:
if uploaded_file.name.endswith(".csv"):
df = pd.read_csv(uploaded_file)
else:
df = pd.read_excel(uploaded_file)

    st.success("تم رفع الملف بنجاح!")

    st.subheader("معاينة البيانات")
    st.dataframe(df, use_container_width=True)

    col1, col2, col3 = st.columns(3)

    col1.metric("عدد السجلات", len(df))
    col2.metric("عدد الأعمدة", len(df.columns))
    col3.metric(
        "القيم الفارغة",
        int(df.isnull().sum().sum())
    )

    st.subheader("الإحصائيات")
    st.write(df.describe(include="all"))

except Exception as e:
    st.error(f"حدث خطأ: {e}")

st.divider()

st.caption("DataWise AI | Developed by Layla Alshoalan")
