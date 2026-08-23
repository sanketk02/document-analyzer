import streamlit as st

from document_reader import extract_text
from ai import ask_ai, summarize_document


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="AI Document Analyzer",
    page_icon="📄",
    layout="wide"
)


# =====================================================
# HEADER
# =====================================================

st.title("📄 AI Document Analyzer")

st.write(
    "Analyze PDF and Word documents using "
    "local AI with Ollama + Llama 3.2."
)


# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.header("Document")

    uploaded_file = st.file_uploader(
        "Upload PDF or DOCX",
        type=["pdf", "docx"]
    )

    st.divider()

    st.caption(
        "AI Model: Llama 3.2 3B"
    )

    st.caption(
        "AI Engine: Ollama"
    )

    st.caption(
        "Processing: Local"
    )


# =====================================================
# MAIN APPLICATION
# =====================================================

if uploaded_file is None:

    st.info(
        "👈 Upload a PDF or DOCX document "
        "from the sidebar to begin."
    )

else:

    # -------------------------------------------------
    # DOCUMENT
    # -------------------------------------------------

    st.success(
        f"Document uploaded: {uploaded_file.name}"
    )

    # Extract document text
    try:

        with st.spinner("Reading document..."):

            document_text = extract_text(
                uploaded_file
            )

    except Exception as error:

        st.error(
            f"Could not read the document: {error}"
        )

        st.stop()


    # -------------------------------------------------
    # CHECK TEXT
    # -------------------------------------------------

    if not document_text.strip():

        st.error(
            "No readable text was found in this document."
        )

        st.stop()


    st.success(
        f"Document loaded successfully. "
        f"{len(document_text):,} characters extracted."
    )


    # -------------------------------------------------
    # DOCUMENT INFORMATION
    # -------------------------------------------------

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Characters",
            f"{len(document_text):,}"
        )

    with col2:

        st.metric(
            "Pages / Sections",
            "Loaded"
        )


    st.divider()


    # =================================================
    # TABS
    # =================================================

    tab1, tab2, tab3 = st.tabs(
        [
            "💬 Ask Question",
            "📝 Summarize",
            "📖 Document Text"
        ]
    )


    # =================================================
    # ASK QUESTION
    # =================================================

    with tab1:

        st.subheader(
            "Ask a question about your document"
        )

        question = st.text_input(
            "Your question",
            placeholder=(
                "Example: What are the key requirements?"
            )
        )

        if st.button(
            "🤖 Ask Llama",
            type="primary"
        ):

            if not question.strip():

                st.warning(
                    "Please enter a question first."
                )

            else:

                st.info(
                    "Llama is analyzing the document. "
                    "This may take some time on an 8 GB RAM PC."
                )

                try:

                    with st.spinner(
                        "Thinking..."
                    ):

                        answer = ask_ai(
                            document_text,
                            question
                        )

                    st.subheader(
                        "AI Answer"
                    )

                    st.markdown(answer)

                except Exception as error:

                    st.error(
                        "Ollama error:"
                    )

                    st.code(
                        str(error)
                    )


    # =================================================
    # SUMMARIZE
    # =================================================

    with tab2:

        st.subheader(
            "Document Summary"
        )

        st.write(
            "The current version analyzes the first "
            "5,000 characters to keep the application "
            "fast on your PC."
        )

        if st.button(
            "📝 Generate Summary",
            type="primary"
        ):

            st.info(
                "Llama is generating the summary..."
            )

            try:

                with st.spinner(
                    "Generating summary..."
                ):

                    summary = summarize_document(
                        document_text
                    )

                st.subheader(
                    "Summary"
                )

                st.markdown(summary)

            except Exception as error:

                st.error(
                    "Ollama error:"
                )

                st.code(
                    str(error)
                )


    # =================================================
    # DOCUMENT TEXT
    # =================================================

    with tab3:

        st.subheader(
            "Extracted Text"
        )

        st.text_area(
            "Document content",
            document_text,
            height=500
        )