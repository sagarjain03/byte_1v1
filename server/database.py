from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Aapka Password
SQLALCHEMY_DATABASE_URL = "postgresql://postgres:sagarjain2003@localhost/byteBattle"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class Problem(Base):
    __tablename__ = "problems"

    id = Column(Integer, primary_key=True, index=True)
    contest_id = Column(Integer)  # e.g., 158
    index = Column(String)        # e.g., "A"
    name = Column(String)
    rating = Column(Integer, nullable=True)
    tags = Column(String)
    # content_html HATA DIYA GAYA HAI (No longer needed)

# Tables create karein
Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()