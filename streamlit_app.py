import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="DataWise AI",
    page_icon="📊",
    layout="wide"
)

st.title("📊 DataWise AI")
st.subheader("مساعد تحليل بيانات المشاريع")

st.write("حللي مبيعات مشروعك واكتشفي أداء منتجاتك بسهولة.")

uploaded_file = st.file_uploader(
    "ارفعي ملف المبيعات CSV",
    type=["csv"]
)

if uploaded_file is not None:

    try:
        data = pd.read_csv(uploaded_file, encoding="utf-8-sig")

        st.success("تم رفع الملف بنجاح!")

        st.subheader("📋 بيانات المبيعات")
        st.dataframe(data, use_container_width=True)

        st.subheader("📊 مؤشرات المشروع")

        st.metric("عدد عمليات البيع", len(data))

        numeric_columns = data.select_dtypes(
            include="number"
        ).columns.tolist()

        def find_column(words):
            for col in data.columns:
                name = str(col).strip().lower()
                if any(word in name for word in words):
                    return col
            return None

        revenue_col = find_column([
            "إجمالي المبيعات", "اجمالي المبيعات",
            "الإيرادات", "الايرادات", "المبيعات",
            "revenue", "sales", "total"
        ])

        product_col = find_column([
            "المنتج", "اسم المنتج", "الصنف",
            "product", "item"
        ])

        quantity_col = find_column([
            "الكمية", "عدد الوحدات",
            "quantity", "qty"
        ])

        date_col = find_column([
            "التاريخ", "تاريخ البيع",
            "date"
        ])

        if revenue_col:

            data[revenue_col] = pd.to_numeric(
                data[revenue_col], errors="coerce"
            )

            total_revenue = data[revenue_col].sum()
            average_revenue = data[revenue_col].mean()

            st.subheader("💰 التحليل المالي")

            c1, c2 = st.columns(2)

            c1.metric(
                "إجمالي الإيرادات",
                f"{total_revenue:,.2f}"
            )

            c2.metric(
                "متوسط المبيعات",
                f"{average_revenue:,.2f}"
            )

            st.subheader("📈 تحليل المبيعات")

            st.bar_chart(data[revenue_col])

        else:
            st.warning(
                "لم يتم التعرف تلقائياً على عمود الإيرادات."
            )

        if product_col:

            st.subheader("🏆 تحليل المنتجات")

            if revenue_col:
                product_sales = (
                    data.groupby(product_col)[revenue_col]
                    .sum()
                    .sort_values(ascending=False)
                )

                st.write("ترتيب المنتجات حسب الإيرادات")

                st.bar_chart(product_sales)

                st.write(
                    "المنتج الأكثر تحقيقاً للإيرادات:",
                    product_sales.index[0]
                )

                st.write(
                    "المنتج الأقل تحقيقاً للإيرادات:",
                    product_sales.index[-1]
                )

            elif quantity_col:
                product_sales = (
                    data.groupby(product_col)[quantity_col]
                    .sum()
                    .sort_values(ascending=False)
                )

                st.bar_chart(product_sales)

        if date_col and revenue_col:

            st.subheader("📅 المبيعات حسب التاريخ")

            data[date_col] = pd.to_datetime(
                data[date_col], errors="coerce"
            )

            daily_sales = (
                data.dropna(subset=[date_col])
                .groupby(date_col)[revenue_col]
                .sum()
                .sort_index()
            )

            st.line_chart(daily_sales)

        st.subheader("📥 تنزيل التقرير")

        report = data.to_csv(
            index=False,
            encoding="utf-8-sig"
        )

        st.download_button(
            label="تحميل تقرير المبيعات CSV",
            data=report,
            file_name="DataWise_Report.csv",
            mime="text/csv"
        )

        st.success("اكتمل تحليل بيانات مشروعك!")

    except Exception as e:

        st.error(f"حدث خطأ أثناء التحليل: {e}")
