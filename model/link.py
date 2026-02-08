from sqlalchemy import TIMESTAMP, Column, Integer, String, func

from database.connect import Base


class Link(Base):
    __tablename__ = "link_store"

    id = Column(Integer, primary_key=True)
    url = Column(String, nullable=False, index=True)
    code = Column(String, nullable=False, unique=True, index=True)
    count = Column(Integer, nullable=True, default=0)
    time_created = Column(TIMESTAMP(timezone=True), server_default=func.now())