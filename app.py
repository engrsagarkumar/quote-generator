import streamlit as st
import random

st.set_page_config(page_title="Random Quote Generator", page_icon="📜")

st.title("📜 Random Quote Generator")

# Some sample quotes
quotes = [
    "The best way to get started is to quit talking and begin doing. – Walt Disney",
    "Don’t let yesterday take up too much of today. – Will Rogers",
    "It’s not whether you get knocked down, it’s whether you get up. – Vince Lombardi",
    "If you are working on something exciting, it will keep you motivated. – Steve Jobs",
    "Success is not in what you have, but who you are. – Bo Bennett",
    "Hard times create strong men, strong men create good times. – G. Michael Hopf",
    "Believe you can and you’re halfway there. – Theodore Roosevelt",
    "Do what you can, with what you have, where you are. – Theodore Roosevelt"
]

if st.button("Generate Quote"):
    st.success(random.choice(quotes))
else:
    st.info("Click the button to get an inspiring quote!")
