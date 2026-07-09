from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import engine, get_db
import models, schemas, crud


models.Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.put("/customers/{customer_id}", response_model=schemas.CustomerResponse)
def update_customer_api(customer_id: int, data: schemas.CustomerUpdate, db: Session = Depends(get_db)):
    updated_customer = crud.update_customer(db=db, customer_id=customer_id, customer_data=data)
    
    if not updated_customer:
        raise HTTPException(status_code=404, detail="Customer not found")
        
    return updated_customer