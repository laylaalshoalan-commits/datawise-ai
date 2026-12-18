import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="DataWise AI",
    page_icon="📊",
    layout="wide"
)

st.title("📊 DataWise AI")
st.subheader("مساعد تحليل بيانات المشاريع")
st.write("حللي مبيعات مشروعك بسهولة وباللغة العربية.")

uploaded_file = st.file_uploader(
    "ارفعي ملف المبيعات CSV",
    type=["csv"]
)

if uploaded_file is not None:
    try:
        data = pd.read_csv(uploaded_file)

        st.success("تم رفع الملف بنجاح!")

        st.subheader("📋 بيانات المبيعات")
        st.dataframe(data, use_container_width=True)

        st.subheader("📈 ملخص البيانات")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("عدد الصفوف", len(data))

        with col2:
            st.metric("عدد الأعمدة", len(data.columns))

        st.subheader("🔍 التحليل المالي")

        numeric_columns = data.select_dtypes(
            include="number"
        ).columns.tolist()

        if numeric_columns:
            selected_column = st.selectbox(
                "اختاري عمود المبيعات أو الإيرادات",
                numeric_columns
            )

            total = data[selected_column].sum()
            average = data[selected_column].mean()
            maximum = data[selected_column].max()

            col1, col2, col3 = st.columns(3)

            col1.metric("الإجمالي", f"{total:,.2f}")
            col2.metric("المتوسط", f"{average:,.2f}")
            col3.metric("أعلى قيمة", f"{maximum:,.2f}")

            st.subheader("📊 الرسم البياني")

            st.bar_chart(data[selected_column])

            st.subheader("📝 تقرير التحليل")

            st.write(
                f"إجمالي القيم في عمود {selected_column}: "
                f"{total:,.2f}"
            )

            st.write(
                f"متوسط القيمة: {average:,.2f}"
            )

            st.write(
                f"أعلى قيمة مسجلة: {maximum:,.2f}"
            )

        else:
            st.warning(
                "لم نجد أعمدة رقمية قابلة للتحليل في الملف."
            )

    except Exception as e:
        st.error(f"حدث خطأ أثناء قراءة الملف: {e}")
