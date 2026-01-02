from pydantic import BaseModel
from typing import List

class MethodInput(BaseModel):
    binary_type: str
    architecture: str
    method_name: str
    assembly: List[str]
