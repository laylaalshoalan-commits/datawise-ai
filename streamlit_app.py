import streamlit as st
import pandas as pd
import io
import re

# =====================================
# إعداد التطبيق
# =====================================

st.set_page_config(
    page_title="DataWise AI",
    page_icon="📊",
    layout="wide"
)

# =====================================
# اكتشاف لغة العميل تلقائياً
# =====================================

try:
    browser_language = (
        st.context.headers
        .get("Accept-Language", "en")
        .split(",")[0]
        .split("-")[0]
        .lower()
    )
except Exception:
    browser_language = "en"

supported_languages = ["ar", "en", "fr", "es", "de"]

language = (
    browser_language
    if browser_language in supported_languages
    else "en"
)

# =====================================
# الترجمات
# =====================================

translations = {
    "ar": {
        "subtitle": "مساعد تحليل بيانات المشاريع",
        "intro": "حللي مبيعات مشروعك واكتشفي أداء منتجاتك وأرباحك بسهولة.",
        "template": "📥 تحميل نموذج ملف المبيعات",
        "instructions": "ارفعي ملف CSV يحتوي على بيانات المبيعات. يفضل أن يتضمن التاريخ والمنتج والكمية والمبيعات والتكلفة والمصروفات.",
        "upload": "📂 ارفعي ملف المبيعات CSV",
        "empty": "الملف فارغ. يرجى رفع ملف يحتوي على بيانات.",
        "success": "تم رفع الملف بنجاح!",
        "preview": "📋 معاينة بيانات المبيعات",
        "columns": "🔍 تحديد أعمدة البيانات",
        "review": "راجعي الأعمدة التي اكتشفها التطبيق، ويمكنك تغييرها:",
        "undefined": "غير محدد",
        "sales_col": "عمود المبيعات / الإيرادات",
        "product_col": "عمود اسم المنتج",
        "quantity_col": "عمود الكمية",
        "cost_col": "عمود إجمالي التكلفة",
        "unit_cost_col": "عمود تكلفة الوحدة",
        "expense_col": "عمود المصروفات",
        "date_col": "عمود التاريخ",
        "select_sales": "يرجى تحديد عمود المبيعات حتى نتمكن من التحليل.",
        "summary": "📈 الملخص المالي",
        "revenue": "إجمالي الإيرادات",
        "transactions": "عدد عمليات البيع",
        "average": "متوسط قيمة البيع",
        "cost": "إجمالي التكلفة",
        "expenses": "إجمالي المصروفات",
        "profit": "الربح التقديري",
        "profit_note": "الربح التقديري محسوب باستخدام بيانات التكلفة والمصروفات المتوفرة في الملف فقط.",
        "no_cost": "لم يتم إدخال بيانات التكلفة أو المصروفات. يمكن عرض الإيرادات، لكن لا يمكن حساب الربح.",
        "products": "🏆 تحليل المنتجات",
        "best": "المنتج الأعلى إيراداً",
        "worst": "المنتج الأقل إيراداً",
        "details": "تفاصيل إيرادات المنتجات:",
        "total_revenue": "إجمالي الإيرادات",
        "date_analysis": "📅 تحليل المبيعات حسب التاريخ",
        "date_error": "لم يتم التعرف على التواريخ الموجودة في الملف.",
        "recommendations": "🤖 توصيات DataWise AI",
        "positive": "إجمالي الإيرادات موجب، ويمكنك متابعة المبيعات ومقارنتها بين الفترات.",
        "review_worst": "راجعي أداء المنتج الأقل إيراداً",
        "follow_best": "تابعي المنتج الأعلى إيراداً",
        "profit_positive": "الربح التقديري موجب وفق البيانات المدخلة.",
        "profit_negative": "توجد خسارة تقديرية وفق البيانات المدخلة. راجعي التكاليف والمصروفات.",
        "profit_zero": "الإيرادات تساوي التكاليف والمصروفات تقريباً.",
        "no_revenue": "لا توجد إيرادات موجبة في البيانات. راجعي عمود المبيعات.",
        "download": "📥 تنزيل تقرير التحليل",
        "excel": "📊 تنزيل تقرير Excel",
        "csv": "📄 تنزيل تقرير CSV",
        "complete": "🎉 اكتمل تحليل بيانات مشروعك!",
        "start": "ابدئي بتحميل نموذج المبيعات أو ارفعي ملف CSV الخاص بمشروعك.",
        "error": "حدث خطأ أثناء قراءة الملف أو تحليله. تأكدي من صحة البيانات وأسماء الأعمدة.",
        "footer": "DataWise AI | مساعد تحليل بيانات المشاريع",
        "language": "اللغة المكتشفة: العربية",
        "report_transactions": "عدد عمليات البيع",
        "report_revenue": "إجمالي الإيرادات",
        "report_average": "متوسط قيمة البيع",
        "report_cost": "إجمالي التكلفة",
        "report_expenses": "إجمالي المصروفات",
        "report_profit": "الربح التقديري",
        "unavailable": "غير متوفر"
    },

    "en": {
        "subtitle": "Business Data Analysis Assistant",
        "intro": "Analyze your sales and discover product performance and business results.",
        "template": "📥 Download Sales Template",
        "instructions": "Upload a CSV file containing sales data. Date, product, quantity, sales, cost and expenses columns are recommended.",
        "upload": "📂 Upload Sales CSV",
        "empty": "The file is empty. Please upload a file containing data.",
        "success": "File uploaded successfully!",
        "preview": "📋 Sales Data Preview",
        "columns": "🔍 Select Data Columns",
        "review": "Review the detected columns. You can change them:",
        "undefined": "Not selected",
        "sales_col": "Sales / Revenue Column",
        "product_col": "Product Name Column",
        "quantity_col": "Quantity Column",
        "cost_col": "Total Cost Column",
        "unit_cost_col": "Unit Cost Column",
        "expense_col": "Expenses Column",
        "date_col": "Date Column",
        "select_sales": "Please select the sales column to continue.",
        "summary": "📈 Financial Summary",
        "revenue": "Total Revenue",
        "transactions": "Number of Sales",
        "average": "Average Sale Value",
        "cost": "Total Cost",
        "expenses": "Total Expenses",
        "profit": "Estimated Profit",
        "profit_note": "Estimated profit is calculated using the cost and expense data available in the file.",
        "no_cost": "No cost or expense data was provided. Revenue can be displayed, but profit cannot be calculated.",
        "products": "🏆 Product Analysis",
        "best": "Highest Revenue Product",
        "worst": "Lowest Revenue Product",
        "details": "Product Revenue Details:",
        "total_revenue": "Total Revenue",
        "date_analysis": "📅 Sales Over Time",
        "date_error": "The dates in the file could not be recognized.",
        "recommendations": "🤖 DataWise AI Recommendations",
        "positive": "Total revenue is positive. Monitor sales and compare performance across periods.",
        "review_worst": "Review the performance of the lowest-revenue product:",
        "follow_best": "Monitor the highest-revenue product:",
        "profit_positive": "Estimated profit is positive based on the provided data.",
        "profit_negative": "An estimated loss was detected. Review costs and expenses.",
        "profit_zero": "Revenue is approximately equal to costs and expenses.",
        "no_revenue": "No positive revenue was found. Check the sales column.",
        "download": "📥 Download Analysis Report",
        "excel": "📊 Download Excel Report",
        "csv": "📄 Download CSV Report",
        "complete": "🎉 Your business data analysis is complete!",
        "start": "Download the sales template or upload your own CSV file.",
        "error": "An error occurred while reading or analyzing the file. Check your data and column names.",
        "footer": "DataWise AI | Business Data Analysis Assistant",
        "language": "Detected language: English",
        "report_transactions": "Number of Sales",
        "report_revenue": "Total Revenue",
        "report_average": "Average Sale Value",
        "report_cost": "Total Cost",
        "report_expenses": "Total Expenses",
        "report_profit": "Estimated Profit",
        "unavailable": "Unavailable"
    },

    "fr": {
        "subtitle": "Assistant d'analyse des données commerciales",
        "intro": "Analysez vos ventes et découvrez les performances de vos produits et de votre entreprise.",
        "template": "📥 Télécharger le modèle de ventes",
        "instructions": "Importez un fichier CSV contenant vos données de ventes.",
        "upload": "📂 Importer un fichier CSV",
        "empty": "Le fichier est vide.",
        "success": "Fichier importé avec succès !",
        "preview": "📋 Aperçu des ventes",
        "columns": "🔍 Sélection des colonnes",
        "review": "Vérifiez les colonnes détectées :",
        "undefined": "Non sélectionné",
        "sales_col": "Colonne des ventes / revenus",
        "product_col": "Colonne du produit",
        "quantity_col": "Colonne de quantité",
        "cost_col": "Coût total",
        "unit_cost_col": "Coût unitaire",
        "expense_col": "Dépenses",
        "date_col": "Date",
        "select_sales": "Veuillez sélectionner la colonne des ventes.",
        "summary": "📈 Résumé financier",
        "revenue": "Chiffre d'affaires total",
        "transactions": "Nombre de ventes",
        "average": "Valeur moyenne des ventes",
        "cost": "Coût total",
        "expenses": "Dépenses totales",
        "profit": "Bénéfice estimé",
        "profit_note": "Le bénéfice estimé utilise les coûts et dépenses disponibles.",
        "no_cost": "Aucune donnée de coût ou de dépense disponible.",
        "products": "🏆 Analyse des produits",
        "best": "Produit au chiffre d'affaires le plus élevé",
        "worst": "Produit au chiffre d'affaires le plus faible",
        "details": "Détails des revenus par produit :",
        "total_revenue": "Chiffre d'affaires total",
        "date_analysis": "📅 Ventes par date",
        "date_error": "Les dates du fichier n'ont pas pu être reconnues.",
        "recommendations": "🤖 Recommandations DataWise AI",
        "positive": "Le chiffre d'affaires total est positif.",
        "review_worst": "Examinez le produit ayant le revenu le plus faible :",
        "follow_best": "Suivez le produit ayant le revenu le plus élevé :",
        "profit_positive": "Le bénéfice estimé est positif.",
        "profit_negative": "Une perte estimée a été détectée. Vérifiez les coûts et les dépenses.",
        "profit_zero": "Les revenus sont approximativement égaux aux coûts et dépenses.",
        "no_revenue": "Aucun revenu positif trouvé.",
        "download": "📥 Télécharger le rapport",
        "excel": "📊 Télécharger le rapport Excel",
        "csv": "📄 Télécharger le rapport CSV",
        "complete": "🎉 Analyse terminée !",
        "start": "Téléchargez le modèle ou importez votre fichier CSV.",
        "error": "Une erreur est survenue pendant l'analyse.",
        "footer": "DataWise AI | Assistant d'analyse commerciale",
        "language": "Langue détectée : français",
        "report_transactions": "Nombre de ventes",
        "report_revenue": "Chiffre d'affaires total",
        "report_average": "Valeur moyenne",
        "report_cost": "Coût total",
        "report_expenses": "Dépenses totales",
        "report_profit": "Bénéfice estimé",
        "unavailable": "Indisponible"
    },

    "es": {
        "subtitle": "Asistente de análisis de datos empresariales",
        "intro": "Analiza tus ventas y descubre el rendimiento de tus productos y de tu negocio.",
        "template": "📥 Descargar plantilla de ventas",
        "instructions": "Sube un archivo CSV con los datos de ventas.",
        "upload": "📂 Subir archivo CSV",
        "empty": "El archivo está vacío.",
        "success": "¡Archivo subido correctamente!",
        "preview": "📋 Vista previa de ventas",
        "columns": "🔍 Seleccionar columnas",
        "review": "Revisa las columnas detectadas:",
        "undefined": "No seleccionado",
        "sales_col": "Columna de ventas / ingresos",
        "product_col": "Columna del producto",
        "quantity_col": "Columna de cantidad",
        "cost_col": "Costo total",
        "unit_cost_col": "Costo unitario",
        "expense_col": "Gastos",
        "date_col": "Fecha",
        "select_sales": "Selecciona la columna de ventas.",
        "summary": "📈 Resumen financiero",
        "revenue": "Ingresos totales",
        "transactions": "Número de ventas",
        "average": "Valor medio de venta",
        "cost": "Costo total",
        "expenses": "Gastos totales",
        "profit": "Beneficio estimado",
        "profit_note": "El beneficio estimado utiliza los costos y gastos disponibles.",
        "no_cost": "No hay datos de costos o gastos.",
        "products": "🏆 Análisis de productos",
        "best": "Producto con mayores ingresos",
        "worst": "Producto con menores ingresos",
        "details": "Detalles de ingresos por producto:",
        "total_revenue": "Ingresos totales",
        "date_analysis": "📅 Ventas por fecha",
        "date_error": "No se pudieron reconocer las fechas del archivo.",
        "recommendations": "🤖 Recomendaciones de DataWise AI",
        "positive": "Los ingresos totales son positivos.",
        "review_worst": "Revisa el producto con menores ingresos:",
        "follow_best": "Supervisa el producto con mayores ingresos:",
        "profit_positive": "El beneficio estimado es positivo.",
        "profit_negative": "Se detectó una pérdida estimada. Revisa los costos y gastos.",
        "profit_zero": "Los ingresos son aproximadamente iguales a los costos y gastos.",
        "no_revenue": "No se encontraron ingresos positivos.",
        "download": "📥 Descargar informe",
        "excel": "📊 Descargar informe Excel",
        "csv": "📄 Descargar informe CSV",
        "complete": "🎉 ¡Análisis completado!",
        "start": "Descarga la plantilla o sube tu archivo CSV.",
        "error": "Ocurrió un error durante el análisis.",
        "footer": "DataWise AI | Asistente de análisis empresarial",
        "language": "Idioma detectado: español",
        "report_transactions": "Número de ventas",
        "report_revenue": "Ingresos totales",
        "report_average": "Valor medio",
        "report_cost": "Costo total",
        "report_expenses": "Gastos totales",
        "report_profit": "Beneficio estimado",
        "unavailable": "No disponible"
    },

    "de": {
        "subtitle": "Assistent für Unternehmensdatenanalyse",
        "intro": "Analysieren Sie Ihre Verkäufe und entdecken Sie die Leistung Ihrer Produkte und Ihres Unternehmens.",
        "template": "📥 Verkaufsvorlage herunterladen",
        "instructions": "Laden Sie eine CSV-Datei mit Ihren Verkaufsdaten hoch.",
        "upload": "📂 CSV-Datei hochladen",
        "empty": "Die Datei ist leer.",
        "success": "Datei erfolgreich hochgeladen!",
        "preview": "📋 Verkaufsvorschau",
        "columns": "🔍 Datenspalten auswählen",
        "review": "Überprüfen Sie die erkannten Spalten:",
        "undefined": "Nicht ausgewählt",
        "sales_col": "Umsatzspalte",
        "product_col": "Produktspalte",
        "quantity_col": "Mengenspalte",
        "cost_col": "Gesamtkosten",
        "unit_cost_col": "Stückkosten",
        "expense_col": "Ausgaben",
        "date_col": "Datum",
        "select_sales": "Bitte wählen Sie die Umsatzspalte aus.",
        "summary": "📈 Finanzübersicht",
        "revenue": "Gesamtumsatz",
        "transactions": "Anzahl der Verkäufe",
        "average": "Durchschnittlicher Verkaufswert",
        "cost": "Gesamtkosten",
        "expenses": "Gesamtausgaben",
        "profit": "Geschätzter Gewinn",
        "profit_note": "Der geschätzte Gewinn basiert auf den verfügbaren Kosten- und Ausgabendaten.",
        "no_cost": "Keine Kosten- oder Ausgabendaten vorhanden.",
        "products": "🏆 Produktanalyse",
        "best": "Produkt mit höchstem Umsatz",
        "worst": "Produkt mit niedrigstem Umsatz",
        "details": "Umsatzdetails nach Produkt:",
        "total_revenue": "Gesamtumsatz",
        "date_analysis": "📅 Verkäufe nach Datum",
        "date_error": "Die Datumsangaben konnten nicht erkannt werden.",
        "recommendations": "🤖 DataWise AI Empfehlungen",
        "positive": "Der Gesamtumsatz ist positiv.",
        "review_worst": "Überprüfen Sie das Produkt mit dem niedrigsten Umsatz:",
        "follow_best": "Beobachten Sie das Produkt mit dem höchsten Umsatz:",
        "profit_positive": "Der geschätzte Gewinn ist positiv.",
        "profit_negative": "Ein geschätzter Verlust wurde festgestellt. Überprüfen Sie Kosten und Ausgaben.",
        "profit_zero": "Umsatz und Kosten sind ungefähr gleich.",
        "no_revenue": "Keine positiven Umsätze gefunden.",
        "download": "📥 Analysebericht herunterladen",
        "excel": "📊 Excel-Bericht herunterladen",
        "csv": "📄 CSV-Bericht herunterladen",
        "complete": "🎉 Analyse abgeschlossen!",
        "start": "Laden Sie die Vorlage herunter oder laden Sie Ihre CSV-Datei hoch.",
        "error": "Beim Analysieren ist ein Fehler aufgetreten.",
        "footer": "DataWise AI | Assistent für Unternehmensdatenanalyse",
        "language": "Erkannte Sprache: Deutsch",
        "report_transactions": "Anzahl der Verkäufe",
        "report_revenue": "Gesamtumsatz",
        "report_average": "Durchschnittlicher Verkaufswert",
        "report_cost": "Gesamtkosten",
        "report_expenses": "Gesamtausgaben",
        "report_profit": "Geschätzter Gewinn",
        "unavailable": "Nicht verfügbar"
    }
}

t = translations[language]

# =====================================
# دعم اتجاه الكتابة
# =====================================

if language == "ar":
    st.markdown("""
    <style>
    .block-container {
        direction: rtl;
        text-align: right;
    }
    </style>
    """, unsafe_allow_html=True)

# =====================================
# واجهة التطبيق
# =====================================

st.title("📊 DataWise AI")
st.subheader(t["subtitle"])
st.write(t["intro"])
st.caption(t["language"])

# =====================================
# نموذج مبيعات تجريبي
# =====================================

sample_data = pd.DataFrame({
    "date": [
        "2026-12-01",
        "2026-12-02",
        "2026-12-03",
        "2026-12-04",
        "2026-12-05"
    ],
    "product": [
        "Coffee",
        "Tea",
        "Coffee",
        "Biscuits",
        "Tea"
    ],
    "quantity": [10, 8, 15, 5, 12],
    "sales": [5000, 2400, 7500, 1000, 3600],
    "cost": [3000, 1400, 4500, 600, 2100],
    "expenses": [200, 100, 250, 50, 150]
})

st.download_button(
    t["template"],
    sample_data.to_csv(index=False).encode("utf-8-sig"),
    file_name="DataWise_Template.csv",
    mime="text/csv"
)

st.info(t["instructions"])

uploaded_file = st.file_uploader(
    t["upload"],
    type=["csv"]
)

# =====================================
# أدوات تحليل البيانات
# =====================================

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


# =====================================
# تحليل الملف
# =====================================

if uploaded_file is not None:

    try:

        try:
            df = pd.read_csv(
                uploaded_file,
                encoding="utf-8-sig"
            )

        except UnicodeDecodeError:
            uploaded_file.seek(0)

            df = pd.read_csv(
                uploaded_file,
                encoding="cp1256"
            )

        if df.empty:
            st.error(t["empty"])
            st.stop()

        st.success("✅ " + t["success"])

        st.subheader(t["preview"])

        st.dataframe(
            df.head(20),
            use_container_width=True
        )

        st.subheader(t["columns"])

        columns = list(df.columns)

        sales_col = find_column(columns, [
            "sales", "revenue", "amount", "total",
            "المبيعات", "الايرادات", "الإيرادات",
            "قيمةالبيع", "اجمالي", "umsatz",
            "ventas", "ventes", "chiffre"
        ])

        product_col = find_column(columns, [
            "product", "item", "name",
            "المنتج", "الصنف", "السلعة",
            "المنتجات", "produkt", "producto"
        ])

        quantity_col = find_column(columns, [
            "quantity", "qty", "الكمية",
            "عدد", "menge", "cantidad"
        ])

        cost_col = find_column(columns, [
            "totalcost", "cost", "التكلفة",
            "التكاليف", "kosten", "costo"
        ])

        unit_cost_col = find_column(columns, [
            "unitcost", "costperunit",
            "تكلفةالوحدة", "stückkosten"
        ])

        expense_col = find_column(columns, [
            "expenses", "expense",
            "المصروفات", "المصاريف",
            "ausgaben", "gastos"
        ])

        date_col = find_column(columns, [
            "date", "التاريخ", "تاريخ",
            "datum", "fecha"
        ])

        st.write(t["review"])

        options = [t["undefined"]] + columns

        def select_column(label, detected):

            index = (
                options.index(detected)
                if detected in options
                else 0
            )

            return st.selectbox(
                label,
                options,
                index=index
            )

        sales_col = select_column(
            t["sales_col"], sales_col
        )

        product_col = select_column(
            t["product_col"], product_col
        )

        quantity_col = select_column(
            t["quantity_col"], quantity_col
        )

        cost_col = select_column(
            t["cost_col"], cost_col
        )

        unit_cost_col = select_column(
            t["unit_cost_col"], unit_cost_col
        )

        expense_col = select_column(
            t["expense_col"], expense_col
        )

        date_col = select_column(
            t["date_col"], date_col
        )

        if sales_col == t["undefined"]:
            st.error(t["select_sales"])
            st.stop()

        # =================================
        # تجهيز البيانات
        # =================================

        data = df.copy()

        data[sales_col] = to_number(
            data[sales_col]
        )

        if quantity_col != t["undefined"]:
            data[quantity_col] = to_number(
                data[quantity_col]
            )

        if cost_col != t["undefined"]:
            data[cost_col] = to_number(
                data[cost_col]
            )

        if unit_cost_col != t["undefined"]:
            data[unit_cost_col] = to_number(
                data[unit_cost_col]
            )

        if expense_col != t["undefined"]:
            data[expense_col] = to_number(
                data[expense_col]
            )

        # =================================
        # المؤشرات المالية
        # =================================

        total_sales = data[sales_col].sum()

        transactions = len(data)

        average_sales = (
            total_sales / transactions
            if transactions else 0
        )

        st.divider()

        st.subheader(t["summary"])

        c1, c2, c3 = st.columns(3)

        c1.metric(
            t["revenue"],
            f"{total_sales:,.2f}"
        )

        c2.metric(
            t["transactions"],
            f"{transactions:,}"
        )

        c3.metric(
            t["average"],
            f"{average_sales:,.2f}"
        )

        # =================================
        # حساب التكاليف والأرباح
        # =================================

        has_cost = (
            cost_col != t["undefined"]
            or (
                unit_cost_col != t["undefined"]
                and quantity_col != t["undefined"]
            )
        )

        has_expenses = (
            expense_col != t["undefined"]
        )

        total_cost = 0
        total_expenses = 0

        if cost_col != t["undefined"]:

            total_cost = data[cost_col].sum()

        elif (
            unit_cost_col != t["undefined"]
            and quantity_col != t["undefined"]
        ):

            total_cost = (
                data[unit_cost_col]
                * data[quantity_col]
            ).sum()

        if has_expenses:

            total_expenses = data[expense_col].sum()

        estimated_profit = None

        if has_cost or has_expenses:

            estimated_profit = (
                total_sales
                - total_cost
                - total_expenses
            )

            st.subheader("💰 " + t["profit"])

            p1, p2, p3 = st.columns(3)

            p1.metric(
                t["cost"],
                f"{total_cost:,.2f}"
            )

            p2.metric(
                t["expenses"],
                f"{total_expenses:,.2f}"
            )

            p3.metric(
                t["profit"],
                f"{estimated_profit:,.2f}"
            )

            st.caption(t["profit_note"])

        else:

            st.warning(t["no_cost"])

        # =================================
        # تحليل المنتجات
        # =================================

        best_product = None
        worst_product = None

        if product_col != t["undefined"]:

            st.divider()

            st.subheader(t["products"])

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
                f"{t['best']}: {best_product}"
            )

            b.warning(
                f"{t['worst']}: {worst_product}"
            )

            st.write(t["details"])

            st.dataframe(
                product_analysis.reset_index(
                    name=t["total_revenue"]
                ),
                use_container_width=True
            )

        # =================================
        # تحليل المبيعات حسب التاريخ
        # =================================

        if date_col != t["undefined"]:

            st.divider()

            st.subheader(t["date_analysis"])

            data[date_col] = pd.to_datetime(
                data[date_col],
                errors="coerce"
            )

            date_analysis = data.dropna(
                subset=[date_col]
            )

            if not date_analysis.empty:

                daily_sales = (
                    date_analysis.groupby(date_col)[sales_col]
                    .sum()
                    .sort_index()
                )

                st.line_chart(daily_sales)

            else:

                st.warning(t["date_error"])

        # =================================
        # التوصيات
        # =================================

        st.divider()

        st.subheader(t["recommendations"])

        if total_sales > 0:

            st.write("📌 " + t["positive"])

            if product_col != t["undefined"]:

                st.write(
                    f"📌 {t['review_worst']} {worst_product}."
                )

                st.write(
                    f"📌 {t['follow_best']} {best_product}."
                )

            if has_cost or has_expenses:

                if estimated_profit > 0:

                    st.success(
                        "📌 " + t["profit_positive"]
                    )

                elif estimated_profit < 0:

                    st.warning(
                        "📌 " + t["profit_negative"]
                    )

                else:

                    st.info(
                        "📌 " + t["profit_zero"]
                    )

        else:

            st.warning(t["no_revenue"])

        # =================================
        # إعداد التقرير
        # =================================

        st.divider()

        st.subheader(t["download"])

        report = pd.DataFrame({

            "Indicator": [
                t["report_transactions"],
                t["report_revenue"],
                t["report_average"],
                t["report_cost"],
                t["report_expenses"]
            ],

            "Value": [
                transactions,
                total_sales,
                average_sales,
                total_cost if has_cost else t["unavailable"],
                total_expenses if has_expenses else t["unavailable"]
            ]

        })

        if has_cost or has_expenses:

            report.loc[len(report)] = [
                t["report_profit"],
                estimated_profit
            ]

        # =================================
        # تنزيل Excel
        # =================================

        report_buffer = io.BytesIO()

        with pd.ExcelWriter(
            report_buffer,
            engine="openpyxl"
        ) as writer:

            report.to_excel(
                writer,
                index=False,
                sheet_name="Analysis Summary"
            )

            data.to_excel(
                writer,
                index=False,
                sheet_name="Sales Data"
            )

        st.download_button(
            t["excel"],
            data=report_buffer.getvalue(),
            file_name="DataWise_Report.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

        # =================================
        # تنزيل CSV
        # =================================

        st.download_button(
            t["csv"],
            data=report.to_csv(
                index=False
            ).encode("utf-8-sig"),
            file_name="DataWise_Report.csv",
            mime="text/csv"
        )

        st.success(t["complete"])

    except Exception as e:

        st.error(t["error"])

        st.caption(
            f"Technical details: {e}"
        )

else:

    st.info(t["start"])

# =====================================
# تذييل التطبيق
# =====================================

st.divider()

st.caption(t["footer"])
