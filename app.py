import streamlit as st 
from analyzer import analyze_sentence
from ai_engine import analyze_with_ai
from storage import save_result, load_result 

st.set_page_config(
    page_title="FluentAI",
    page_icon="🌐",
    layout="centered"
)


with st.sidebar:
    st.title("🌐 FluentAI")
    st.caption("AI English Writing Assistant")

    st.divider()

    st.subheader("Features")
    st.write("✓ Grammar Correction")
    st.write("✓ Natural Expressions")
    st.write("✓ Korean Explanations")
    st.write("✓ Analysis History")

    st.divider()

    st.subheader("About")
    st.write("Powered by Google Gemini")
    st.write("Developed with Python")
    st.caption("Version 1.0.0")

st.title("🌐 FluentAI")
st.subheader("Your Personal AI English Tutor")

st.write("Improve your English with AI-powered feedback.")

sentence = st.text_area("Enter your English sentence",
    placeholder="Type your English sentence here...",
    height=150
)

if st.button("Analyze Sentence", type="primary"):
    if not sentence.strip():
        st.warning("Please enter an English sentence.")

    else:
        try:
            result = analyze_sentence(sentence)

            st.subheader("Sentence Analysis")

            col1, col2 = st.columns(2)

            col1.metric("Characters", result["character_count"])
            col2.metric("Words", result["word_count"])

            with st.spinner("AI is analyzing your sentence..."):
                ai_result = analyze_with_ai(sentence)

            st.subheader("AI Feedback")
            st.markdown(ai_result)

            result["ai_analysis"] = ai_result
            save_result(result)

            st.success("Analysis saved successfully!")

        except Exception as e:
            st.error("Analysis failed. Please try again.")

st.divider()

with st.expander("Analysis History"):
    history = load_result()

    if isinstance(history, dict):
        history = [history]

    if not history:
        st.info("No analysis history yet.")

    for item in reversed(history):
        st.write(item["sentence"])
        st.divider()

st.caption("Powered by Google Gemini | Built with Python")