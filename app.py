import streamlit as st

st.title("Toontown Rewritten Combos")
tab1, tab2 = st.tabs(["Sound", "TBD"])

tab1.subheader("Sound")
sound_gags = {"Bike Horn": [4,"images/gags/sound/Bike_Horn_Icon.png"],
              "Whistle": [7, "images/gags/sound/Whistle_Icon.png"],
              "Bugle": [11, "images/gags/sound/Bugle_Icon.png"],
              "Aoogah": [16, "images/gags/sound/Aoogah_Icon.png"],
              "Elephant Trunk": [21, "images/gags/sound/Elephant_Trunk_Icon.png"],
              "Foghorn": [50, "images/gags/sound/Foghorn_Icon.png"],
              "Opera Singer": [90, "images/gags/sound/Opera_Singer_Icon.png"]}

tab1.badge("Assume all sound gags are fully maxed.")

# expand = st.expander("My label", icon=":material/info:")
# expand.write("Inside the expander.")
col1, col2, col3, col4 = tab1.columns(4)
with col1:
    gag_icon1 = st.empty()
    toon1 = st.popover("Toon 1")
    gag1 = toon1.radio("Select Gag:", sound_gags, key="toon1")
with col2:
    gag_icon2 = st.empty()
    toon2 = st.popover("Toon 2")
    gag2 = toon2.radio("Select Gag:", sound_gags, key="toon2")
with col3:
    gag_icon3 = st.empty()
    toon3 = st.popover("Toon 3")
    gag3 = toon3.radio("Select Gag:", sound_gags, key="toon3")
with col4:
    gag_icon4 = st.empty()
    toon4 = st.popover("Toon 4")
    gag4 = toon4.radio("Select Gag:", sound_gags, key="toon4")

gag_icon1.image(sound_gags[gag1][1])
gag_icon2.image(sound_gags[gag2][1])
gag_icon3.image(sound_gags[gag3][1])
gag_icon4.image(sound_gags[gag4][1])
# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    pass # for now...

