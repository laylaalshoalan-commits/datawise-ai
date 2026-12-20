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
        data = pd.read_csv(
            uploaded_file,
            encoding="utf-8-sig"
        )

        st.success("تم رفع الملف بنجاح!")

        st.subheader("📋 بيانات المبيعات")
        st.dataframe(
            data,
            use_container_width=True
        )

        st.subheader("📊 مؤشرات المشروع")
        st.metric("عدد عمليات البيع", len(data))

        def find_column(words):
            for col in data.columns:
                name = str(col).strip().lower()

                if any(word in name for word in words):
                    return col

            return None

        revenue_col = find_column([
            "إجمالي المبيعات",
            "اجمالي المبيعات",
            "الإيرادات",
            "الايرادات",
            "المبيعات",
            "revenue",
            "sales",
            "total"
        ])

        product_col = find_column([
            "المنتج",
            "اسم المنتج",
            "الصنف",
            "product",
            "item"
        ])

        quantity_col = find_column([
            "الكمية",
            "عدد الوحدات",
            "quantity",
            "qty"
        ])

        date_col = find_column([
            "التاريخ",
            "تاريخ البيع",
            "date"
        ])

        # التحليل المالي

        if revenue_col:

            data[revenue_col] = pd.to_numeric(
                data[revenue_col],
                errors="coerce"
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

        # تحليل المنتجات

        if product_col and revenue_col:

            st.subheader("🏆 تحليل المنتجات")

            product_data = data.dropna(
                subset=[revenue_col]
            ).copy()

            product_data[product_col] = (
                product_data[product_col]
                .fillna("غير محدد")
                .astype(str)
            )

            product_sales = (
                product_data.groupby(
                    product_col,
                    as_index=False
                )[revenue_col]
                .sum()
                .sort_values(
                    revenue_col,
                    ascending=False
                )
            )

            if not product_sales.empty:

                st.write("ترتيب المنتجات حسب الإيرادات")

                st.bar_chart(
                    product_sales,
                    x=product_col,
                    y=revenue_col
                )

                st.dataframe(
                    product_sales,
                    hide_index=True,
                    use_container_width=True
                )

                st.write(
                    "المنتج الأكثر تحقيقاً للإيرادات:",
                    product_sales.iloc[0][product_col]
                )

                st.write(
                    "المنتج الأقل تحقيقاً للإيرادات:",
                    product_sales.iloc[-1][product_col]
                )

        elif product_col and quantity_col:

            st.subheader("🏆 تحليل المنتجات حسب الكمية")

            quantity_data = data.dropna(
                subset=[quantity_col]
            ).copy()

            quantity_data[quantity_col] = pd.to_numeric(
                quantity_data[quantity_col],
                errors="coerce"
            )

            quantity_sales = (
                quantity_data.groupby(
                    product_col,
                    as_index=False
                )[quantity_col]
                .sum()
                .sort_values(
                    quantity_col,
                    ascending=False
                )
            )

            st.bar_chart(
                quantity_sales,
                x=product_col,
                y=quantity_col
            )

        # المبيعات حسب التاريخ

        if date_col and revenue_col:

            st.subheader("📅 المبيعات حسب التاريخ")

            data[date_col] = pd.to_datetime(
                data[date_col],
                errors="coerce"
            )

            daily_sales = (
                data.dropna(subset=[date_col])
                .groupby(date_col)[revenue_col]
                .sum()
                .sort_index()
            )

            st.line_chart(daily_sales)

        # تنزيل التقرير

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

        st.error(
            f"حدث خطأ أثناء التحليل: {e}"
        )
