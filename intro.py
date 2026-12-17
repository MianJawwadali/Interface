import streamlit as st

st.title("Talk to agent")
st.write("This app demonstrates the conversational agent.")

obtMarks=st.number_input("Enter obtained marks:", min_value=0, max_value=1100, step=1)
totalMarks=st.number_input("Enter total marks:", min_value=0, max_value=1100, step=1)

if st.button("Calculate Percentage"):
    if totalMarks > 0:
        percentage = (obtMarks / totalMarks) * 100
        st.write(f"Percentage: {percentage:.2f}%")
    else:
        st.write("Total marks must be greater than zero.")