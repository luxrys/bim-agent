import streamlit as st

from agent.agent import run_agent


st.set_page_config(

    page_title="BIM Compliance Agent",

    page_icon="🏗️",

    layout="wide"
)


st.title(
    "🏗️ BIM Compliance Agent"
)

st.caption(
    "AI-powered IFC model inspection"
)


st.markdown(
    """
This prototype uses a DeepSeek-powered Agent
to inspect an IFC building model through
deterministic BIM checking tools.
"""
)


st.divider()


# ------------------------------------------------
# Sidebar
# ------------------------------------------------

with st.sidebar:

    st.header(
        "BIM Model"
    )

    st.success(
        "Model loaded"
    )

    st.markdown(
        """
**Model:** `data/model.ifc`

**Checks:**

- Door Width
- Door Opening Consistency
"""
    )

    st.divider()

    st.markdown(
        """
### Demo Rule

Door opening width:

**≥ 900 mm**

This is a configurable prototype
threshold, not a universal building code.
"""
    )


# ------------------------------------------------
# Example queries
# ------------------------------------------------

st.subheader(
    "Ask the BIM Agent"
)


examples = [

    "检查这个 BIM 模型",

    "检查所有门的开启宽度",

    "检查门洞尺寸是否存在不一致",

    "这个 BIM 模型里有多少樘门？"

]


cols = st.columns(4)


selected_query = None


for index, example in enumerate(
    examples
):

    with cols[index]:

        if st.button(
            example,
            use_container_width=True
        ):

            selected_query = example


# ------------------------------------------------
# Chat input
# ------------------------------------------------

query = st.chat_input(
    "请输入你的 BIM 检查需求..."
)


if selected_query:

    query = selected_query


if query:

    st.chat_message(
        "user"
    ).write(
        query
    )

    with st.chat_message(
        "assistant"
    ):

        with st.spinner(
            "Analyzing BIM model..."
        ):

            try:

                result = run_agent(
                    query
                )

                st.markdown(
                    result
                )

            except Exception as e:

                st.error(
                    f"Agent error: {e}"
                )