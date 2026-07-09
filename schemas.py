from pydantic import BaseModel, Field

class CustomerUpdate(BaseModel):
    
    full_name: str = Field(..., min_length=2, max_length=100)
    phone: str = Field(..., min_length=10, max_length=15)
    address: str = Field(..., min_length=5)

class CustomerResponse(BaseModel):
    id: int
    full_name: str
    phone: str
    address: str

    class Config:
        from_attributes = True