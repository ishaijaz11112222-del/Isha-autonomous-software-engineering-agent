
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="AI-Powered HR Management API",
    description="HR management backend for the Autonomous Software Engineering Agent",
    version="1.0.0"
)


class Employee(BaseModel):
    name: str
    email: str
    department: str
    position: str


employees = []


@app.get("/")
def home():
    return {
        "message": "AI-Powered HR Management API is running"
    }


@app.post("/employees")
def create_employee(employee: Employee):

    employee_id = len(employees) + 1

    employee_data = {
        "id": employee_id,
        **employee.model_dump()
    }

    employees.append(employee_data)

    return {
        "message": "Employee created successfully",
        "employee": employee_data
    }


@app.get("/employees")
def get_employees():
    return {
        "employees": employees
    }


@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):

    for employee in employees:

        if employee["id"] == employee_id:
            return employee

    raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )


@app.put("/employees/{employee_id}")
def update_employee(
    employee_id: int,
    employee: Employee
):

    for index, existing_employee in enumerate(employees):

        if existing_employee["id"] == employee_id:

            updated_employee = {
                "id": employee_id,
                **employee.model_dump()
            }

            employees[index] = updated_employee

            return {
                "message": "Employee updated successfully",
                "employee": updated_employee
            }

    raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )


@app.delete("/employees/{employee_id}")
def delete_employee(employee_id: int):

    for index, employee in enumerate(employees):

        if employee["id"] == employee_id:

            deleted_employee = employees.pop(index)

            return {
                "message": "Employee deleted successfully",
                "employee": deleted_employee
            }

    raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )
