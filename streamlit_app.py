import streamlit as st
import periodictable
import pandas as pd

st.set_page_config(page_title="Professional Periodic Table Pro", page_icon="⚛️", layout="wide")

st.title("🔬 Professional Chemical Element Analyzer")
st.write("ආවර්තිතා වගුවේ මූලද්‍රව්‍ය 118 ම පරික්ෂා කළ හැකි පද්ධතියකි.")

# මූලද්‍රව්‍ය ලැයිස්තුව ලබා ගැනීම
elements = [el for el in periodictable.elements]
el_names = [f"{el.number} - {el.name} ({el.symbol})" for el in elements if el.number != 0]

st.sidebar.header("සෙවුම් පුවරුව")
selected_el_str = st.sidebar.selectbox("මූලද්‍රව්‍යයක් තෝරන්න:", el_names)

atomic_number = int(selected_el_str.split(" - ")[0])
element = periodictable.elements[atomic_number]

st.header(f"මූලද්‍රව්‍යය: {element.name} ({element.symbol})")

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Atomic Number", element.number)
with col2:
    st.metric("Atomic Mass", f"{element.mass:.4f} u")
with col3:
    density = getattr(element, 'density', 'N/A')
    st.metric("Density", f"{density} g/cm³")

st.divider()

# පරමාණුක ව්‍යුහය (Bohr Model) පිළිබඳ විස්තර
st.subheader("⚛️ පරමාණුක ව්‍යුහය")
st.info(f"මෙහි න්‍යෂ්ටිය වටා ප්‍රෝටෝන {element.number} ක් සහ ඉලෙක්ට්‍රෝන {element.number} ක් පවතී.")

# දත්ත වගුව
details = {
    "නම": element.name,
    "සංකේතය": element.symbol,
    "පරමාණුක අංකය": element.number,
    "පරමාණුක ස්කන්ධය": element.mass
}
df = pd.DataFrame(details.items(), columns=["Property", "Value"])
st.table(df)
