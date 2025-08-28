from sqlalchemy.orm import Session
from models import Review
from schemas import ReviewCreate, ReviewUpdate
from fastapi import HTTPException

def create_review(db: Session, review: ReviewCreate):
    db_review = Review(**review.dict())
    db.add(db_review)
    db.commit()
    db.refresh(db_review)
    return db_review

def get_reviews_by_product(db: Session, prod_id: int):
    return db.query(Review).filter(Review.prod_id == prod_id).all()

def update_review(db: Session, rev_id: int, review: ReviewUpdate):
    db_review = db.query(Review).filter(Review.rev_id == rev_id).first()
    if not db_review:
        raise HTTPException(status_code=404, detail="Review not found")
    if review.user_id != db_review.user_id:
        raise HTTPException(status_code=403, detail="Not authorized to update this review")
    if db_review:
        db_review.rating = review.rating
        db_review.comment = review.comment
        db.commit()
        db.refresh(db_review)
    return db_review

def delete_review(db: Session, rev_id: int, user_id: int):
    db_review = db.query(Review).filter(Review.rev_id == rev_id).first()
    if not db_review:
        raise HTTPException(status_code=404, detail="Review not found")
    if db_review.user_id != user_id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this review")
    if db_review:
        db.delete(db_review)
        db.commit()
    return db_review
