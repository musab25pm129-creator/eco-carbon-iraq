import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

# =========================================================
# 1. المعادلات الحسابية المكمنية والاقتصادية (الخلفية البرمجية)
# =========================================================
def calculate_mmp(temp, n_c7, mw_c7):
    """حساب ضغط الامتزاج الأدنى باستخدام علاقة Cronquist"""
    exponent = 0.744206 + (0.01151 * n_c7)
    mmp = 15.988 * (temp ** exponent) * (mw_c7 ** 0.28628)
    return mmp

def calculate_storage_and_profit(area, h, phi, swi, rho_co2, price):
    """حساب السعة التخزينية للكربون والعوائد المالية المتوقعة"""
    bulk_vol = area * h
    # كفاءة التخزين الجيولوجي المعتمدة عالمياً هي 5% في هذه المعادلة المبسطة
    storage_kg = bulk_vol * phi * (1 - swi) * rho_co2 * 0.05
    storage_tons = storage_kg / 1000
    total_profit = storage_tons * price
    return storage_tons, total_profit

# =========================================================
# 2. تصميم واجهة المستخدم التفاعلية (المنصة المرئية)
# =========================================================
# إعدادات الصفحة العامة للمتصفح
st.set_page_config(page_title="Eco-Carbon Iraq", page_icon="🌱", layout="wide")

# ترويسة المنصة العلوية بتصميم متناسق وجذاب
st.markdown("""
    <div style="background: linear-gradient(135deg, #1e3d59 0%, #17b978 100%); padding: 25px; border-radius: 12px; text-align: center; color: white; margin-bottom: 25px;">
        <h1 style="margin: 0; font-size: 30px; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;">🌱 منصة إيكو - كربون العراق (Eco-Carbon Iraq)</h1>
        <p style="margin: 8px 0 0 0; font-size: 15px; opacity: 0.9;">المنصة الذكية المتقدمة لتقييم حقن وتخزين غاز CO₂ وعوائد الكربون البيئية والاقتصادية</p>
    </div>
""", unsafe_allow_html=True)

# إنشاء تبويبات الفصل بين أقسام المشروع الهندسي
tab1, tab2 = st.tabs(["🛢️ حساب ضغط الامتزاج الأدنى (MMP)", "🌍 سعة التخزين والتحليل المالي الحي"])

# --- التبويب الأول: حسابات الـ MMP ---
with tab1:
    st.markdown("<h3 style='color: #1e3d59;'>تخمين ضغط الامتزاج الأدنى (Cronquist Correlation)</h3>", unsafe_allow_html=True)
    st.info("يستخدم هذا القسم لحساب أقل ضغط مطلوب لحدوث الامتزاج الكامل بين النفط والغاز المحقون لزيادة الاستخلاص.")
    
    col1, col2, col3 = st.columns(3)
    with col1: 
        temp = st.number_input("درجة حرارة المكمن (°F)", value=150.0, help="Reservoir Temperature")
    with col2: 
        n_c7 = st.slider("نسبة المكونات الثقيلة C7+ (%)", 0.0, 100.0, 20.0, help="Mole percent of heptanes and heavier")
    with col3: 
        mw_c7 = st.number_input("الوزن الجزيئي لـ C7+", value=200.0, help="Molecular weight of C7+")
        
    if st.button("احسب ضغط MMP الفعلي", type="primary"):
        mmp_result = calculate_mmp(temp, n_c7, mw_c7)
        st.success(f"الضغط الأدنى المتوقع للامتزاج هو: {mmp_result:,.2f} psi")

# --- التبويب الثاني: حسابات سعة التخزين والاقتصاد ---
with tab2:
    st.markdown("<h3 style='color: #1e3d59;'>حساب سعة التخزين الجيولوجية والأثر المالي</h3>", unsafe_allow_html=True)
    left_col, right_col = st.columns([1, 1.2])
    
    with left_col:
        st.subheader("📋 معطيات المكمن والسوق")
        area = st.number_input("مساحة المكمن (م²)", value=1000000.0, step=10000.0)
        h = st.number_input("سمك المكمن الصافي (متر)", value=25.0, step=1.0)
        phi = st.slider("المسامية المكمنية (Porosity)", 0.01, 0.50, 0.20)
        swi = st.slider("التشبع المائي الأولي (Swi)", 0.0, 0.90, 0.25)
        rho_co2 = st.number_input("كثافة CO₂ في ظروف المكمن (كغم/م³)", value=650.0)
        price = st.number_input("سعر طن الكربون العالمي الحالي ($)", value=60.0)

    with right_col:
        st.subheader("📊 لوحة النتائج والتحليل (Dashboard)")
        
        # استدعاء معادلة الحساب مباشرة من نفس الملف
        storage_tons, total_profit = calculate_storage_and_profit(area, h, phi, swi, rho_co2, price)
        
        # عرض النتائج كبطاقات رقمية سريعة ومبهرة للجنة المناقشة
        m_col1, m_col2 = st.columns(2)
        m_col1.metric(label="إجمالي السعة التخزينية الآمنة للمكمن", value=f"{storage_tons:,.1f} طن")
        m_col2.metric(label="العوائد المالية المتوقعة من بيع كربونات التخزين", value=f"${total_profit:,.2f}")
        
        st.markdown("---")
        # بناء رسم بياني ديناميكي لحساسية الأرباح بناءً على تغير سعر طن الكربون العالمي
        prices = np.linspace(20, 120, 50)
        profits = storage_tons * prices
        
        fig, ax = plt.subplots(figsize=(6, 3.2))
        ax.plot(prices, profits / 1e6, color='#1e3d59', linewidth=2.5, label="منحنى الأرباح المتوقعة")
        ax.scatter([price], [total_profit / 1e6], color='#17b978', s=120, zorder=5, label="نقطة السعر الحالية")
        
        ax.set_title("تحليل حساسية الأرباح بتغير سعر الكربون العالمي", fontsize=10, weight='bold', pad=10)
        ax.set_xlabel("سعر طن الكربون ($)", fontsize=8)
        ax.set_ylabel("إجمالي الأرباح المتوقعة (مليون دولار)", fontsize=8)
        ax.legend(fontsize=7)
        ax.grid(True, linestyle='--', alpha=0.5)
        
        st.pyplot(fig)

# التذييل المخصص للجامعة والكلية
st.markdown("<br><hr><p style='text-align: center; color: #777; font-size: 11px;'>جامعة الموصل - كلية الهندسة - قسم هندسة النفط © 2026</p>", unsafe_allow_html=True)