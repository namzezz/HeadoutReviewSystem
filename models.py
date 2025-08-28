from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base

class User(Base):
    __tablename__ = "users"
    
    user_id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    
    reviews = relationship("Review", back_populates="user")

class Product(Base):
    __tablename__ = "products"
    
    prod_id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    desc = Column(String)

    reviews = relationship("Review", back_populates="product")

class Review(Base):
    __tablename__ = "reviews"
    
    rev_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"), nullable=False)
    prod_id = Column(Integer, ForeignKey("products.prod_id"), nullable=False)
    rating = Column(Integer, nullable=False)
    comment = Column(String)
    timestamp = Column(DateTime, default=datetime.utcnow)
    
    user = relationship("User", back_populates="reviews")
    product = relationship("Product", back_populates="reviews")
