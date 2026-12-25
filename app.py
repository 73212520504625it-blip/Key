import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

# Load API key from .env
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

# Configure the Streamlit page
st.set_page_config(
    page_title="AI Text Summarizer",
    page_icon="📝",
    layout="centered"
)

st.title("📝 AI Text Summarizer")
st.write("Turn long text into a clear and easy-to-read summary.")

# Text input
user_text = st.text_area(
    "Enter or paste your text",
    height=250,
    placeholder="Paste your paragraph or article here..."
)

# User options
summary_length = st.selectbox(
    "Summary length",
    ["Short", "Medium", "Long"]
)

summary_format = st.selectbox(
    "Summary format",
    ["Paragraph", "Bullet points"]
)

# Generate summary
if st.button("Summarize", type="primary"):
    if not user_text.strip():
        st.warning("Please enter some text first.")

    elif not api_key or api_key == "PASTE_YOUR_GROQ_API_KEY_HERE":
        st.error("Groq API key is missing. Add it to your .env file.")

    else:
        length_guide = {
            "Short": "Summarize in 2 to 3 sentences.",
            "Medium": "Summarize in one paragraph of about 4 to 6 sentences.",
            "Long": "Write a detailed summary covering all important ideas."
        }

        format_guide = {
            "Paragraph": "Write the summary as a paragraph.",
            "Bullet points": "Write the summary as clear bullet points."
        }

        prompt = f"""
Summarize the text below accurately.
Do not add information that is not present in the original text.
Use simple English.
{length_guide[summary_length]}
{format_guide[summary_format]}

TEXT:
{user_text}
"""

        try:
            with st.spinner("AI is preparing your summary..."):
                client = Groq(api_key=api_key)
                result = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[
                        {
                            "role": "system",
                            "content": "You are an accurate and helpful text summarizer."
                        },
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0.2,
                    max_tokens=1200
                )

                summary = result.choices[0].message.content.strip()

            st.subheader("Your Summary")
            st.write(summary)

            st.download_button(
                "Download Summary",
                data=summary,
                file_name="summary.txt",
                mime="text/plain"
            )

        except Exception as error:
            st.error(f"Unable to generate summary: {error}")

st.divider()
st.caption("Built with Python, Streamlit and Groq")
