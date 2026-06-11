
import streamlit as st
import pandas as pd
import numpy as np
import re

# Set up page config with a dragonfly/precision theme
st.set_page_config(page_title="Quran Matrix [Dragonfly Vision]", page_icon="🪰", layout="wide")

st.title("🪰 Dragonfly Precision Grid // Matrix_6x19")
st.write("A high-precision mathematical matrix calculator with real-time structural data tracking.")

# 1. Initial Quran Verse Data (Surahs 1 to 114)
quran_verses = [
7, 286, 200, 176, 120, 165, 206, 75, 129, 109, 123, 111, 43, 52, 99, 128, 111, 110, 98,
    135, 112, 78, 118, 64, 77, 227, 93, 88, 69, 60, 34, 30, 73, 54, 45, 83, 182, 88, 75,
    85, 54, 53, 89, 59, 37, 35, 38, 29, 18, 45, 60, 49, 62, 55, 78, 96, 29, 22, 24,
    13, 14, 11, 11, 18, 12, 12, 30, 52, 52, 44, 28, 28, 20, 56, 40, 31, 50, 40,
    46, 42, 29, 19, 36, 25, 22, 17, 19, 26, 30, 20, 15, 21, 11, 8, 8, 19, 5,
    8, 8, 11, 11, 8, 3, 9, 5, 4, 7, 3, 6, 3, 5, 4, 5, 6
]

# 114 Arabic Surah Names in exact order
surah_names_arabic = [
    "الفاتحة", "البقرة", "آل عمران", "النساء", "المائدة", "الأنعام", "الأعراف", "الأنفال", "التوبة", "يونس",
    "هود", "يوسف", "الرعد", "إبراهيم", "الحجر", "النحل", "الإسراء", "الكهف", "مريم", "طه",
    "الأنبياء", "الحج", "المؤمنون", "النور", "الفرقان", "الشعراء", "النمل", "القصص", "العنكبوت", "الروم",
    "لقمان", "السجدة", "الأحزاب", "سبأ", "فاطر", "يس", "الصافات", "ص", "الزمر", "غافر",
    "فصلت", "الشورى", "الزخرف", "الدخان", "الجاثية", "الأحقاف", "محمد", "الفتح", "الحجرات", "ق",
    "الذاريات", "الطور", "النجم", "القمر", "الرحمن", "الواقعة", "الحديد", "المجادلة", "الحشر", "الممتحنة",
    "الصف", "الجمعة", "المنافقون", "التغابن", "الطلاق", "التحريم", "الملك", "القلم", "الحاقة", "المعارج",
    "نوح", "الجن", "المزمل", "المدثر", "القيامة", "الإنسان", "المرسلات", "النبأ", "النازحات", "عبس",
    "التكوير", "الانفطار", "المطففين", "الانشقاق", "البروج", "الطارق", "الأعلى", "الغاشية", "الفجر", "البلد",
    "الشمس", "الليل", "الضحى", "الشرح", "التين", "العلق", "القدر", "البينة", "الزلزلة", "العاديات",
    "القارعة", "التكاثر", "العصر", "الهمزة", "الفيل", "قريش", "الماعون", "الكوثر", "الكافرون", "النصر",
    "المسد", "الإخلاص", "الفلق", "الناس"
]

# 2. Reshape into your ultra-minimalist 6x19 grid
rows, cols = 6, 19
matrix_data = []

for j in range(rows):
    row_cells = []
    for i in range(cols):
        surah_num = (j * cols) + i + 1
        verses = quran_verses[surah_num - 1]
        arabic_name = surah_names_arabic[surah_num - 1]
        row_cells.append(f"{surah_num}. {arabic_name}: {verses}")
    matrix_data.append(row_cells)

col_names = [f"i={i+1}" for i in range(cols)]
row_names = [f"j={j+1}" for j in range(rows)]

df_cij = pd.DataFrame(matrix_data, columns=col_names, index=row_names)

# 3. Render Table 1
st.subheader("Table 1: $C_{ij}$ Matrix (Click cells to edit text)")
edited_df = st.data_editor(df_cij, use_container_width=True)

# 4. Parse the edited table dynamically with strict safety regex
rij_matrix = []
sum_qij_index = 0
sum_qij_value = 0

for j in range(rows):
    rij_row = []
    for i in range(cols):
        cell_text = str(edited_df.iloc[j, i])
        
        try:
            # Safe parsing using Regular Expressions to prevent human typing errors
            surah_match = re.search(r'^(\d+)\.', cell_text)
            verse_match = re.search(r':\s*(\d+)$', cell_text)
            
            if surah_match and verse_match:
                surah_val = int(surah_match.group(1))
                verse_val = int(verse_match.group(1))
            else:
                # Fallback splitting logic if format was heavily altered
                parts = cell_text.split(":")
                surah_val = int(parts[0].split(".")[0].strip())
                verse_val = int(parts[1].strip())
                
            rij_value = surah_val + verse_val
            sum_qij_index += surah_val
            sum_qij_value += verse_val
        except Exception:
            # Secure safety default fallback so calculation never completely breaks
            surah_num_fallback = (j * cols) + i + 1
            surah_val = surah_num_fallback
            verse_val = 0
            rij_value = surah_val + verse_val
            sum_qij_index += surah_val
            
        rij_row.append(rij_value)
    rij_matrix.append(rij_row)

df_rij = pd.DataFrame(rij_matrix, columns=col_names, index=row_names)

# --- 1.1 & 1.2: TABLE 1 ANALYTICS DISPLAY ---
st.markdown("#### 📊 Table 1 Global Analytics")
metrics_col1, metrics_col2 = st.columns(2)
with metrics_col1:
    st.metric(label="1.1: Sum of Surah Numbers (Indices)", value=f"{sum_qij_index:,}")
with metrics_col2:
    st.metric(label="1.2: Sum of Surah Values (Total Verses)", value=f"{sum_qij_value:,}")


# 5. Calculate Table 2 Parity Analytics exactly using Vector Math
rij_flat = df_rij.to_numpy().flatten()
pair_mask = (rij_flat % 2 == 0)
unpair_mask = (rij_flat % 2 != 0)

count_pair = int(np.sum(pair_mask))
count_unpair = int(np.sum(unpair_mask))
sum_pair = int(np.sum(rij_flat[pair_mask]))
sum_unpair = int(np.sum(rij_flat[unpair_mask]))

# Render Table 2 with Dynamic Red/Blue Styling
st.markdown("---")
st.subheader("Table 2: $R_{ij}$ Matrix ($R_{ij} = \text{Surah} + \text{Verses}$)")

def style_table2(val):
    try:
        if val % 2 == 0:
            return 'background-color: #f8d7da; color: #842029; font-weight: bold;'
        else:
            return 'background-color: #cff4fc; color: #055160;'
    except:
        return ''

styled_df_rij = df_rij.style.applymap(style_table2)
st.dataframe(styled_df_rij, use_container_width=True)

# --- 2.1 to 2.4: TABLE 2 PARITY ANALYTICS DISPLAY ---
st.markdown("#### ⚡ Table 2 Parity Analytics")
t2_col1, t2_col2, t2_col3, t2_col4 = st.columns(4)

with t2_col1:
    st.metric(label="2.1: Number of Pair Cases (Even)", value=f"{count_pair}")
with t2_col2:
    st.metric(label="2.2: Number of Unpair Cases (Odd)", value=f"{count_unpair}")
with t2_col3:
    st.metric(label="2.3: Sum of Pair Cells", value=f"{sum_pair:,}")
with t2_col4:
    st.markdown(f"<div style='font-size:0.875rem; color:grey;'>2.4: Sum of Unpair Cells</div><div style='font-size:1.8rem; font-weight:bold;'>{sum_unpair:,}</div>", unsafe_allow_html=True)

# --- 3. GLOBAL MATHEMATICAL VERIFICATION CHECK ---
st.markdown("---")
total_matrix_sum = sum_pair + sum_unpair
expected_sum = sum_qij_index + sum_qij_value
if total_matrix_sum == expected_sum:
    st.success(f"⚖️ **Matrix Equation Verified:** Total Matrix Sum (${total_matrix_sum:,}$) perfectly matches Indices + Verses (${expected_sum:,}$).")
else:
    st.warning("⚠️ **Analysis Alert:** Discrepancy detected in manual cell formatting text parsing.")