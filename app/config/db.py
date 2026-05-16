from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


DATABASE_URL = "postgresql://sahilnegi@localhost/ai_resume_engine"

engine = create_engine(DATABASE_URL)
Session_Local = sessionmaker(
    autocomit= False,
    autoflush=False,
    bing = engine
)