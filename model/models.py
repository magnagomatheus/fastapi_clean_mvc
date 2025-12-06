from typing import Optional, List
from sqlmodel import SQLModel, Field, Relationship

class AddressBase(SQLModel):
    logradouro: str = Field(index=True)
    numero: int = Field(index=True)
    estado: str = Field(index=True)
    cidade: str = Field(index=True)
    bairro: str = Field(index=True) 

# Creating the Address class to relate to Person
class Address(AddressBase, table=True):
    address_id: int | None = Field(default=None, primary_key = True, index=True)
    person: Optional["Person"] = Relationship(back_populates="address")


# ---------- PERSON ----------

class PersonBase(SQLModel):
    name: str = Field(index=True)

class Person(PersonBase, table=True):
    person_id: int | None = Field(default=None, primary_key = True, index=True)
    address_id: int = Field(foreign_key="address.address_id")
    address: Optional[Address] = Relationship(back_populates="person")