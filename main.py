from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
import crud, schemas
import models

app = FastAPI()
Base.metadata.create_all(bind=engine)

# Dependency for DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/review", response_model=schemas.ReviewOut)
def create_review(review: schemas.ReviewCreate, db: Session = Depends(get_db)):
    return crud.create_review(db, review)

@app.get("/{prod_id}/review", response_model=list[schemas.ReviewOut])
def get_reviews(prod_id: int, db: Session = Depends(get_db)):
    return crud.get_reviews_by_product(db, prod_id)

@app.put("/reviews/{rev_id}", response_model=schemas.ReviewOut)
def update_review(rev_id: int, review: schemas.ReviewUpdate, db: Session = Depends(get_db)):
    updated = crud.update_review(db, rev_id, review)
    if not updated:
        raise HTTPException(status_code=404, detail="Review not found")
    return updated

@app.delete("/review/{rev_id}")
def delete_review(rev_id: int, user_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_review(db, rev_id, user_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Review not found")
    return {"message": "Review deleted successfully"}
