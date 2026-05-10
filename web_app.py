import streamlit as st
from spellchecker import SpellChecker

spell = SpellChecker()

st.title("✨ LexiFix : The Intelligent Autocorrect Tool")
st.write("Type a sentence below to fix spelling errors instantly.")

user_input = st.text_input("Enter text:", placeholder="I lovv python programing")

if user_input:
    words = user_input.split()
    corrected_sentence = []
    misspelled = spell.unknown(words)

    for word in words:
        if word in misspelled:
            correction = spell.correction(word)
            corrected_sentence.append(f"**{correction}**") # Bold the fix
        else:
            corrected_sentence.append(word)

    st.subheader("Fixed Result:")
    st.success(" ".join(corrected_sentence))
