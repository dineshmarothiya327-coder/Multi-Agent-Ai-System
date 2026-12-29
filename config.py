import os

from dotenv import load_dotenv

load_dotenv()


def get_secret(name: str) -> str:
    value = os.getenv(name)
    if value:
        return value

    try:
        import streamlit as st
        from streamlit.errors import StreamlitSecretNotFoundError

        value = st.secrets.get(name)
    except (ImportError, KeyError, FileNotFoundError, StreamlitSecretNotFoundError):
        value = None

    if not value:
        raise RuntimeError(
            f"Missing {name}. Set it in the local .env file or in "
            "Streamlit Cloud Settings > Secrets."
        )

    os.environ[name] = str(value)
    return str(value)
