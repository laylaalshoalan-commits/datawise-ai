import streamlit as st
import pandas as pd
import io
import re

st.set_page_config(
    page_title="DataWise AI",
    page_icon="📊",
    layout="wide"
)

st.title("📊 DataWise AI")
st.subheader("مساعد تحليل بيانات المشاريع")
st.write("حللي مبيعات مشروعك واكتشفي أداء منتجاتك وأرباحك بسهولة.")

# نموذج تجريبي جاهز
sample_data = pd.DataFrame({
    "date": ["2026-12-01", "2026-12-02", "2026-12-03",
             "2026-12-04", "2026-12-05"],
    "product": ["قهوة", "شاي", "قهوة", "بسكويت", "شاي"],
    "quantity": [10, 8, 15, 5, 12],
    "sales": [5000, 2400, 7500, 1000, 3600],
    "cost": [3000, 1400, 4500, 600, 2100],
    "expenses": [200, 100, 250, 50, 150]
})

st.download_button(
    "📥 تحميل نموذج ملف المبيعات",
    sample_data.to_csv(index=False).encode("utf-8-sig"),
    file_name="DataWise_Template.csv",
    mime="text/csv"
)

st.info(
    "ارفعي ملف CSV يحتوي على بيانات المبيعات. "
    "يفضل أن يتضمن التاريخ والمنتج والكمية والمبيعات والتكلفة والمصروفات."
)

uploaded_file = st.file_uploader(
    "📂 ارفعي ملف المبيعات CSV",
    type=["csv"]
)


def normalize(text):
    text = str(text).lower().strip()
    text = re.sub(r"[\s_\-]+", "", text)
    return text


def find_column(columns, keywords):
    for col in columns:
        name = normalize(col)
        for word in keywords:
            if word in name:
                return col
    return None


def to_number(series):
    return pd.to_numeric(
        series.astype(str)
        .str.replace(",", "", regex=False)
        .str.replace("،", "", regex=False)
        .str.replace(r"[^\d.\-]", "", regex=True),
        errors="coerce"
    ).fillna(0)


if uploaded_file is not None:

    try:
        try:
            df = pd.read_csv(uploaded_file, encoding="utf-8-sig")
        except UnicodeDecodeError:
            uploaded_file.seek(0)
            df = pd.read_csv(uploaded_file, encoding="cp1256")

        if df.empty:
            st.error("الملف فارغ. يرجى رفع ملف يحتوي على بيانات.")
            st.stop()

        st.success("✅ تم رفع الملف بنجاح!")

        st.subheader("📋 معاينة بيانات المبيعات")
        st.dataframe(df.head(20), use_container_width=True)

        st.subheader("🔍 تحديد أعمدة البيانات")

        columns = list(df.columns)

        sales_col = find_column(columns, [
            "sales", "revenue", "amount", "total",
            "المبيعات", "الايرادات", "الإيرادات",
            "قيمةالبيع", "اجمالي"
        ])

        product_col = find_column(columns, [
            "product", "item", "name",
            "المنتج", "الصنف", "السلعة", "المنتجات"
        ])

        quantity_col = find_column(columns, [
            "quantity", "qty", "الكمية", "عدد"
        ])

        cost_col = find_column(columns, [
            "totalcost", "cost", "التكلفة", "التكاليف"
        ])

        unit_cost_col = find_column(columns, [
            "unitcost", "costperunit", "تكلفةالوحدة"
        ])

        expense_col = find_column(columns, [
            "expenses", "expense", "المصروفات", "المصاريف"
        ])

        date_col = find_column(columns, [
            "date", "التاريخ", "تاريخ"
        ])

        st.write("راجعي الأعمدة التي اكتشفها التطبيق، ويمكنك تغييرها:")

        options = ["غير محدد"] + columns

        def select_column(label, detected):
            index = options.index(detected) if detected in options else 0
            return st.selectbox(label, options, index=index)

        sales_col = select_column("عمود المبيعات / الإيرادات", sales_col)
        product_col = select_column("عمود اسم المنتج", product_col)
        quantity_col = select_column("عمود الكمية", quantity_col)
        cost_col = select_column("عمود إجمالي التكلفة", cost_col)
        unit_cost_col = select_column("عمود تكلفة الوحدة", unit_cost_col)
        expense_col = select_column("عمود المصروفات", expense_col)
        date_col = select_column("عمود التاريخ", date_col)

        if sales_col == "غير محدد":
            st.error("يرجى تحديد عمود المبيعات حتى نتمكن من التحليل.")
            st.stop()

        # تجهيز البيانات
        data = df.copy()

        data[sales_col] = to_number(data[sales_col])

        if quantity_col != "غير محدد":
            data[quantity_col] = to_number(data[quantity_col])

        if cost_col != "غير محدد":
            data[cost_col] = to_number(data[cost_col])

        if unit_cost_col != "غير محدد":
            data[unit_cost_col] = to_number(data[unit_cost_col])

        if expense_col != "غير محدد":
            data[expense_col] = to_number(data[expense_col])

        total_sales = data[sales_col].sum()
        transactions = len(data)
        average_sales = total_sales / transactions if transactions else 0

        st.divider()
        st.subheader("📈 الملخص المالي")

        c1, c2, c3 = st.columns(3)

        c1.metric("إجمالي الإيرادات", f"{total_sales:,.2f}")
        c2.metric("عدد عمليات البيع", f"{transactions:,}")
        c3.metric("متوسط قيمة البيع", f"{average_sales:,.2f}")

        # حساب التكاليف والمصروفات
        has_cost = (
            cost_col != "غير محدد"
            or (
                unit_cost_col != "غير محدد"
                and quantity_col != "غير محدد"
            )
        )

        has_expenses = expense_col != "غير محدد"

        total_cost = 0
        total_expenses = 0

        if cost_col != "غير محدد":
            total_cost = data[cost_col].sum()

        elif (
            unit_cost_col != "غير محدد"
            and quantity_col != "غير محدد"
        ):
            total_cost = (
                data[unit_cost_col] * data[quantity_col]
            ).sum()

        if has_expenses:
            total_expenses = data[expense_col].sum()

        if has_cost or has_expenses:
            estimated_profit = (
                total_sales - total_cost - total_expenses
            )

            st.subheader("💰 تحليل الربح التقديري")

            p1, p2, p3 = st.columns(3)

            p1.metric("إجمالي التكلفة", f"{total_cost:,.2f}")
            p2.metric("إجمالي المصروفات", f"{total_expenses:,.2f}")
            p3.metric("الربح التقديري", f"{estimated_profit:,.2f}")

            st.caption(
                "الربح التقديري محسوب باستخدام بيانات التكلفة "
                "والمصروفات المتوفرة في الملف فقط."
            )

        else:
            st.warning(
                "لم يتم إدخال بيانات التكلفة أو المصروفات. "
                "يمكن عرض الإيرادات، لكن لا يمكن حساب الربح الحقيقي."
            )

        # تحليل المنتجات
        if product_col != "غير محدد":

            st.divider()
            st.subheader("🏆 تحليل المنتجات")

            product_analysis = (
                data.groupby(product_col)[sales_col]
                .sum()
                .sort_values(ascending=False)
            )

            st.bar_chart(product_analysis)

            best_product = product_analysis.idxmax()
            worst_product = product_analysis.idxmin()

            a, b = st.columns(2)

            a.success(
                f"المنتج الأعلى إيراداً: {best_product}"
            )

            b.warning(
                f"المنتج الأقل إيراداً: {worst_product}"
            )

            st.write("تفاصيل إيرادات المنتجات:")
            st.dataframe(
                product_analysis.reset_index(name="إجمالي الإيرادات"),
                use_container_width=True
            )

        # تحليل المبيعات حسب التاريخ
        if date_col != "غير محدد":

            st.divider()
            st.subheader("📅 تحليل المبيعات حسب التاريخ")

            data[date_col] = pd.to_datetime(
                data[date_col],
                errors="coerce"
            )

            date_analysis = data.dropna(subset=[date_col])

            if not date_analysis.empty:

                daily_sales = (
                    date_analysis.groupby(date_col)[sales_col]
                    .sum()
                    .sort_index()
                )

                st.line_chart(daily_sales)

            else:
                st.warning("لم يتم التعرف على التواريخ الموجودة في الملف.")

        # توصيات مبسطة
        st.divider()
        st.subheader("🤖 توصيات DataWise AI")

        if total_sales > 0:

            st.write("📌 إجمالي الإيرادات موجب، ويمكنك متابعة المبيعات ومقارنتها بين الفترات.")

            if product_col != "غير محدد":
                st.write(
                    f"📌 راجعي أداء المنتج الأقل إيراداً: {worst_product}."
                )

                st.write(
                    f"📌 تابعي المنتج الأعلى إيراداً: {best_product}."
                )

            if has_cost or has_expenses:
                if estimated_profit > 0:
                    st.success(
                        "📌 الربح التقديري موجب وفق البيانات المدخلة."
                    )
                elif estimated_profit < 0:
                    st.warning(
                        "📌 توجد خسارة تقديرية وفق البيانات المدخلة. "
                        "راجعي التكاليف والمصروفات."
                    )
                else:
                    st.info(
                        "📌 الإيرادات تساوي التكاليف والمصروفات تقريباً."
                    )

        else:
            st.warning(
                "لا توجد إيرادات موجبة في البيانات. "
                "راجعي عمود المبيعات."
            )

        # تنزيل التقرير
        st.divider()
        st.subheader("📥 تنزيل تقرير التحليل")

        report = pd.DataFrame({
            "المؤشر": [
                "عدد عمليات البيع",
                "إجمالي الإيرادات",
                "متوسط قيمة البيع",
                "إجمالي التكلفة",
                "إجمالي المصروفات"
            ],
            "القيمة": [
                transactions,
                total_sales,
                average_sales,
                total_cost if has_cost else "غير متوفر",
                total_expenses if has_expenses else "غير متوفر"
            ]
        })

        if has_cost or has_expenses:
            report.loc[len(report)] = [
                "الربح التقديري",
                estimated_profit
            ]

        report_buffer = io.BytesIO()

        with pd.ExcelWriter(
            report_buffer,
            engine="openpyxl"
        ) as writer:
            report.to_excel(
                writer,
                index=False,
                sheet_name="ملخص التحليل"
            )

            data.to_excel(
                writer,
                index=False,
                sheet_name="بيانات المبيعات"
            )

        st.download_button(
            "📊 تنزيل تقرير Excel",
            data=report_buffer.getvalue(),
            file_name="DataWise_Report.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

        st.download_button(
            "📄 تنزيل تقرير CSV",
            data=report.to_csv(index=False).encode("utf-8-sig"),
            file_name="DataWise_Report.csv",
            mime="text/csv"
        )

        st.success("🎉 اكتمل تحليل بيانات مشروعك!")

    except Exception as e:
        st.error(
            "حدث خطأ أثناء قراءة الملف أو تحليله. "
            "تأكدي من صحة البيانات وأسماء الأعمدة."
        )
        st.caption(f"تفاصيل الخطأ: {e}")

else:
    st.info(
        "ابدئي بتحميل نموذج المبيعات أو ارفعي ملف CSV الخاص بمشروعك."
    )

st.divider()
st.caption("DataWise AI | مساعد تحليل بيانات المشاريع")
