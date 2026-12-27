
from pydantic import BaseModel, Field
from typing import Literal


class ClassificationResult(BaseModel):

    category: Literal[
        "Electrical",
        "Mechanical",
        "Sensor",
        "Unknown"
    ] = Field(description="Category of the maintenance issue")

    priority: Literal[
        "Low",
        "Medium",
        "High"
    ] = Field(description="Urgency of the maintenance issue")
