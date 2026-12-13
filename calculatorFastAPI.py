from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Calculator API")

# Request model
class CalculatorInput(BaseModel):
    num1: float
    num2: float
    operation: str

# Home endpoint
@app.get("/")
def home():
    return {"message": "Welcome to Calculator API"}

# Calculator endpoint
@app.post("/calculate")
def calculate(data: CalculatorInput):

    num1 = data.num1
    num2 = data.num2
    operation = data.operation.lower()

    if operation == "add":
        result = num1 + num2

    elif operation == "subtract":
        result = num1 - num2

    elif operation == "multiply":
        result = num1 * num2

    elif operation == "divide":
        if num2 == 0:
            raise HTTPException(
                status_code=400,
                detail="Cannot divide by zero"
            )
        result = num1 / num2

    else:
        raise HTTPException(
            status_code=400,
            detail="Invalid operation"
        )

    return {
        "num1": num1,
        "num2": num2,
        "operation": operation,
        "result": result
    }