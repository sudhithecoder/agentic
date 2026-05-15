from llm import client

import streamlit as st

total_modules = 5
deployment_name = "gpt-4o"

@st.dialog("Track Progress")
def track_progress(learning_history, module_finished):
    completed_count = len(module_finished)
    progress = completed_count / total_modules
    prompt = f"You are learning progress tracking agent, analyse the learner's learning history - {learning_history} and generate its progress in four line."

    if not learning_history:
        return "📌 You have not completed any module yet. Start learning to track progress!"
    with st.spinner("Generating Progress"):
        response = client.chat.completions.create(
            model=deployment_name,
            messages=[
                {"role": "system", "content": "You are a progress tracking agent"},
                {"role": "user", "content": prompt},
            ],
            max_tokens=1000,
        )
    if response:
        st.progress(progress)
        st.write(f"{len(module_finished)} module completed" )
    st.write(response.choices[0].message.content)