import streamlit as st

from router import route_request


# ==========================================
# Page configuration
# ==========================================

st.set_page_config(
    page_title="Cost-Aware Multi-Model Router",
    page_icon="🤖",
    layout="wide"
)


# ==========================================
# Title
# ==========================================

st.title(
    "🤖 Cost-Aware Multi-Model Router"
)

st.write(
    "The system first tries a fast model. "
    "If the request is uncertain or complex, "
    "it automatically escalates to a stronger model."
)


# ==========================================
# User input
# ==========================================

user_input = st.text_area(
    "Enter your question:",
    height=150,
    placeholder="Ask anything..."
)


# ==========================================
# Run
# ==========================================

if st.button("Run"):

    if not user_input.strip():

        st.warning(
            "Please enter a question."
        )

    else:

        with st.spinner(
            "Analyzing your request..."
        ):

            result = route_request(
                user_input
            )


        # ==================================
        # Answer
        # ==================================

        st.subheader("Answer")

        st.write(
            result["answer"]
        )


        st.divider()


        # ==================================
        # Metrics
        # ==================================

        col1, col2, col3 = st.columns(3)


        with col1:

            st.metric(
                "Model Used",
                result["model"]
            )


        with col2:

            st.metric(
                "Confidence",
                f"{result['confidence']:.0%}"
            )


        with col3:

            st.metric(
                "Escalated",
                "Yes" if result["escalated"]
                else "No"
            )


        # ==================================
        # Routing information
        # ==================================

        st.info(
            f"Routing reason: {result['reason']}"
        )


        st.caption(
            f"Complexity: {result['complexity']}"
        )