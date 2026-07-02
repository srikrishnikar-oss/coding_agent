import streamlit as st

from graph import graph

st.title("AI Coding Agent")

prompt = st.text_area("Enter coding task")

if st.button("Generate"):

    try:
        result = graph.invoke({

            "prompt": prompt,
            "debug_attempts": 0,

        })
    except Exception as exc:
        error_message = str(exc)
        if "RESOURCE_EXHAUSTED" in error_message or "429" in error_message:
            st.error(
                "The model provider rejected this request because its quota or rate limit was exhausted. "
                "Wait for the quota window to reset, switch GOOGLE_MODEL/API provider, or enable billing."
            )
        else:
            st.error(error_message)
        st.stop()

    st.subheader("Generated Code")

    st.code(result["code"])

    st.subheader("Program Output")

    st.text(result["output"])

    st.subheader("Final Answer")

    st.write(result["final_answer"])
