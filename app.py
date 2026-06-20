import streamlit as st

st.set_page_config(page_title="JSR IL Converter", layout="centered", page_icon="")
st.title("Jet Set Radio IL Converter")


LEVEL_DATA = {
    "Shibuya GG": 600,
    "Love Trap": 700,
    "The Montster Of Kogane": 600,
    "No. 540": 600,
    "Kogane Circus": 800,
    "Benten Boogie": 800,
    "Graffiti High": 500,
    "Noise Reduction": 800,
    "Love Attack": 800,
    "Tag or Die": 600,
    "Rock n Roll Grind": 999,
    "Explosion": 999,
    "Fight or Flight": 999,
    "Benten Burning": 999,
    "Behind The Mask": 800
}


st.header("JSR IGT -> Leaderboard Time")
with st.container(border=True):
    # Select level to automatically fetch the baseline limit
    selected_level_1 = st.selectbox("Which Level", list(LEVEL_DATA.keys()), key="lvl_1")
    start_time_limit = LEVEL_DATA[selected_level_1]
    
    st.info(f"Starts with **{start_time_limit}** seconds.")
    
    # User inputs their raw leftover clock values from the screen
    raw_seconds = st.number_input("IGT Time", min_value=0.0, max_value=float(start_time_limit), value=float(start_time_limit), step=1.0, format="%.3f")
        
    if st.button("Convert", type="primary", key="calc_1"):
        elapsed_seconds = start_time_limit - raw_seconds
        
        minutes = int(elapsed_seconds // 60)
        seconds = int(elapsed_seconds % 60)
        milliseconds = int(round((elapsed_seconds - int(elapsed_seconds)) * 1000))

        formatted_time = f"{minutes:02d}:{seconds:02d}.{milliseconds:03d}"
        
        st.success(f" **Leaderboard Time:** `{formatted_time}`")
        st.code(formatted_time, language="text")

st.markdown("---")

# --- SECTION 2: Leaderboard Time -> Raw Screen Clock ---
st.header("Leaderboard Time to JSR IGT")
with st.container(border=True):
    selected_level_2 = st.selectbox("Select Level", list(LEVEL_DATA.keys()), key="lvl_2")
    base_limit_2 = LEVEL_DATA[selected_level_2]
    
    m_col, s_col, ms_col = st.columns(3)
    m_val = m_col.number_input("Minutes Elapsed", min_value=0, value=0)
    s_val = s_col.number_input("Seconds Elapsed", min_value=0, max_value=59, value=0)
    ms_val = ms_col.number_input("Milliseconds Elapsed", min_value=0, max_value=999, value=0)
    
    if st.button("Covert", key="calc_2"):
        # Reconstruct total elapsed runtime seconds
        total_elapsed = (m_val * 60) + s_val + (ms_val / 1000.0)
        
        # Equation: Raw Leftover Clock = Base Limit - Total Elapsed
        raw_clock_leftover = base_limit_2 - total_elapsed
        
        if raw_clock_leftover < 0:
            st.error("Error: Entered run time exceeds the maximum time capacity for this level!")
        else:
            st.metric(label="IGT", value=f"{raw_clock_leftover:.3f} s")
            st.code(f"{raw_clock_leftover:.3f}", language="text")
