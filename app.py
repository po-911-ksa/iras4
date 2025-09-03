import streamlit as st
import pandas as pd
from io import StringIO

# ----------------------------------------------------------
# تخزين البيانات داخل الكود
# ----------------------------------------------------------
csv_data = """sepal_length,sepal_width,petal_length,petal_width,species
5.1,3.5,1.4,0.2,Iris-setosa
4.9,3,1.4,0.2,Iris-setosa
4.7,3.2,1.3,0.2,Iris-setosa
4.6,3.1,1.5,0.2,Iris-setosa
5,3.6,1.4,0.2,Iris-setosa
5.4,3.9,1.7,0.4,Iris-setosa
6.7,3,5.2,2.3,Iris-virginica
6.3,2.5,5,1.9,Iris-virginica
7,3.2,4.7,1.4,Iris-versicolor
6.4,3.2,4.5,1.5,Iris-versicolor
"""

# تحويل النص إلى DataFrame
df = pd.read_csv(StringIO(csv_data))

# ----------------------------------------------------------
# واجهة Streamlit
# ----------------------------------------------------------
st.set_page_config(page_title="🌸 Iris Explorer", layout="wide")
st.title("🌸 استكشاف بيانات Iris بدون مكتبات إضافية")

# عرض البيانات
st.header("📊 البيانات الخام")
st.dataframe(df, use_container_width=True)

# البحث
st.header("🔍 البحث داخل البيانات")
search_term = st.text_input("ابحث عن كلمة (مثلاً: setosa, virginica, versicolor):")
if search_term:
    results = df[df.apply(lambda row: row.astype(str).str.contains(search_term, case=False).any(), axis=1)]
    if not results.empty:
        st.success(f"تم العثور على {len(results)} صفوف مطابقة ✅")
        st.dataframe(results, use_container_width=True)
    else:
        st.warning("⚠️ لا توجد نتائج مطابقة")

# إحصائيات وصفية
st.header("📈 ملخص إحصائي للبيانات")
st.write(df.describe())

# توزيع الأنواع (Bar chart من Streamlit)
st.header("🌺 توزيع الأنواع")
species_count = df["species"].value_counts()
st.bar_chart(species_count)

# علاقات بسيطة بين الأعمدة (Scatter-like)
st.header("📉 العلاقة بين Sepal Length و Petal Length")
st.line_chart(df[["sepal_length","petal_length"]])

# شرح البيانات
st.header("📝 شرح البيانات")
st.markdown("""
- **sepal_length**: طول السبلات.  
- **sepal_width**: عرض السبلات.  
- **petal_length**: طول البتلات.  
- **petal_width**: عرض البتلات.  
- **species**: نوع الزهرة (Setosa 🌸, Versicolor 🌼, Virginica 🌺).
""")
