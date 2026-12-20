import streamlit as st
from sqlalchemy import create_engine, URL
from sqlalchemy.orm import sessionmaker


@st.cache_resource
def get_session_factory():
    # Use MySQL if configured in .streamlit/secrets.toml (local dev or cloud MySQL)
    if "database" in st.secrets:
        cfg = st.secrets["database"]

        url = URL.create(
            "mysql+mysqlconnector",
            username=cfg["user"],
            password=cfg["password"],
            host=cfg["host"],
            port=int(cfg["port"]),
            database=cfg["database"],
        )

        engine = create_engine(
            url,
            pool_pre_ping=True,
            pool_recycle=1800,
        )
    else:
        # Fallback to SQLite when deployed without MySQL secrets
        engine = create_engine(
            "sqlite:///pediatrace_demo.db",
            connect_args={"check_same_thread": False},
        )

    return sessionmaker(
        bind=engine,
        expire_on_commit=False,
    )


SessionLocal = get_session_factory()