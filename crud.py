from sqlalchemy.orm import Session
from models import CustomerModel
from schemas import CustomerUpdate

def update_customer(db: Session, customer_id: int, customer_data: CustomerUpdate):

    customer = db.query(CustomerModel).filter(CustomerModel.id == customer_id).first()
    
    if not customer:
        return None
        
    customer.full_name = customer_data.full_name
    customer.phone = customer_data.phone
    customer.address = customer_data.address
    
    db.commit()
    db.refresh(customer)
    
    return customer