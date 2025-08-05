# Pydantic

## How does Pydantic Works ?

1. **Define a Pydantic model** that represents the **ideal schema** of the data.
    - This includes the expected fields, their types and any validation constraints.

2. **Instantiate the model with raw input data** (usually a dictionary or JSON-like structure)
    - Pydantic will automatically **validate** the data and **coerce** it into the correct Python types (if possible).
    - If the data does not meet the model's requirements, Pydantic raises the `validationError`

3. **Pass the validated model object** to function or use it throughout your application.
    - This ensures that every part of your program works with **clean, type-safe and logically valid data.**