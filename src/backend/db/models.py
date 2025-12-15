from sqlalchemy import Column, String
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class TextbookChapter(Base):
    __tablename__ = "textbook_chapters"

    id = Column(String, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(String)

