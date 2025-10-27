from sqlalchemy import Column, Integer, String, Enum, ForeignKey
from sqlalchemy.orm import relationship
from database import Base
import enum

class RoleEnum(str, enum.Enum):
    reg_emp = "reg_emp"
    hr = "hr"
    manager = "manager"
    server = "server"

class Employee(Base):
    __tablename__ = "rev_employees"

    emp_id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False)
    password = Column(String(255), nullable=False)
    full_name = Column(String(100))
    email = Column(String(100))
    roles = relationship("Role", back_populates="employee")

class Role(Base):
    __tablename__ = "rev_roles"

    role_id = Column(Integer, primary_key=True, index=True)
    emp_id = Column(Integer, ForeignKey("rev_employees.emp_id", ondelete="CASCADE"))
    role_name = Column(Enum(RoleEnum))
    employee = relationship("Employee", back_populates="roles")
