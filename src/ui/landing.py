"""
Landing page shown when no Groq API key has been entered.
"""

import streamlit as st


def render_landing() -> None:
    st.title("HR Policy Assistant")
    st.info("Enter your Groq API key in the sidebar to begin.", icon="🔑")
    st.markdown("""

**What the demo shows:**

| Stage | What Happens |
|---|---|
**Input Rail (LLM 1)** | Guard model classifies intent - blocks off-topic, jailbreak |
**FAISS RAG** | Finds the 3 most relevent HR Policy chunks from the vector store |
**Answer (LLM 2)** | chat models generates an answer grounded only in retrieved policy |
**Output Rail** | Regex scan ensures no sensitive data leaked in the response |

**Ask about:** leave, vacation, sick days, parental leave, remote work, benefits, 401K,
performance reviews,code of conduct, harassment, PIP, promotions...

**Try blocking:** a jailbreak attempt, an off-topic question, asking a colleague's salary,
or including your SSN in the message.
    """)

