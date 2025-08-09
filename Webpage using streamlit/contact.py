import streamlit as st

def app():
    st.title("Hello, Sanvith!")
    st.subheader("Ayush is a pookie")
    st.markdown("# This is a simple ***Streamlit*** app to greet _Sanvith_ and share a fun fact about Ayush.")
    st.write("Did you know that Ayush is often referred to as a 'pookie'? It's a term of endearment that highlights his playful and affectionate nature.")
    st.balloons()
    st.header("Enjoy")

    if __name__ == "__main__":
        app()