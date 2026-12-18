import streamlit as st
import pandas as pd

st.set_page_config(
page_title="DataWise AI",
page_icon="📊",
layout="wide"
)

st.title("📊 DataWise AI")
st.subheader("مساعدك الذكي لتحليل بيانات مشروعك التجاري")

st.markdown("""
أهلاً بك في DataWise AI 👋

ارفع ملف مبيعاتك وسنساعدك على فهم أداء مشروعك
واكتشاف الأرباح والخسائر والمنتجات الأكثر مبيعاً.
""")

st.divider()

st.header("📁 ارفع ملف المبيعات")

uploaded_file = st.file_uploader(
"اختر ملف Excel أو CSV",
type=["csv", "xlsx"]
)

if uploaded_file is not None:

try:
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.success("تم رفع الملف بنجاح!")

    st.subheader("👀 معاينة البيانات")
    st.dataframe(df, use_container_width=True)

    st.subheader("📈 ملخص البيانات")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("عدد السجلات", len(df))

    with col2:
        st.metric("عدد الأعمدة", len(df.columns))

    with col3:
        st.metric("الخلايا الفارغة", int(df.isnull().sum().sum()))

    st.subheader("📊 الإحصائيات")

    st.write(df.describe(include="all"))

    st.success("تم تحليل البيانات الأولي بنجاح!")

except Exception as e:
    st.error(f"حدث خطأ أثناء قراءة الملف: {e}")

st.divider()

st.caption("DataWise AI | Smart Business Data Analysis")
st.caption("Developed by Layla Alshoalan")
