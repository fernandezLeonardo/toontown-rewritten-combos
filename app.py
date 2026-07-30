import streamlit as st

st.title("Toontown Rewritten Combos")
tab1, tab2 = st.tabs(["Sound", "TBD"])

tab1.subheader("Sound")
sound_gags = {"Bike Horn": 4,
              "Whistle": 7,
              "Bugle": 11,
              "Aoogah": 16,
              "Elephant Trunk": 21,
              "Foghorn": 50,
              "Opera Singer": 90}

tab1.badge("Assume all sound gags are fully maxed.")

# expand = st.expander("My label", icon=":material/info:")
# expand.write("Inside the expander.")
col1, col2, col3, col4 = tab1.columns(4)
with col1:
    gag_icon = st.empty()
    toon1 = st.popover("Toon 1")
    gag1 = toon1.radio("Select Gag:", sound_gags, key="toon1")
with col2:
    gag_icon2 = st.empty()
    toon2 = st.popover("Toon 2")
    toon2.radio("Select Gag:", sound_gags, key="toon2")
with col3:
    gag_icon3 = st.empty()
    toon3 = st.popover("Toon 3")
    toon3.radio("Select Gag:", sound_gags, key="toon3")
with col4:
    gag_icon4 = st.empty()
    toon4 = st.popover("Toon 4")
    toon4.radio("Select Gag:", sound_gags, key="toon4")

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    pass # for now...

