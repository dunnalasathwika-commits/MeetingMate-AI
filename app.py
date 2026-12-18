import streamlit as st
from backend import prepare_meeting, save_meeting

st.set_page_config(page_title="MeetingMate AI", page_icon="🤝")

st.title("🤝 MeetingMate AI")
st.write("Your intelligent meeting preparation assistant")

contact = st.text_input("Contact Name")
agenda = st.text_area("Meeting Agenda")

if st.button("Prepare My Meeting"):
    if contact and agenda:
        with st.spinner("Preparing your meeting brief..."):
            try:
                result = prepare_meeting(contact, agenda)
                st.subheader("Your Meeting Brief")
                st.write(result)
            except Exception as e:
                st.error(f"Error: {e}")
    else:
        st.warning("Please enter contact name and meeting agenda.")
st.divider()
st.subheader("Save Meeting Notes")

notes_contact = st.text_input("Contact Name", key="notes_contact")
notes = st.text_area("What was discussed?", key="notes")

if st.button("Save Meeting"):
    if notes_contact and notes:
        try:
            st.success(save_meeting(notes_contact, notes))
        except Exception as e:
            st.error(f"Error: {e}")
    else:
        st.warning("Enter contact name and meeting notes.")