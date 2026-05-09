from pydantic import BaseModel
from enum import Enum
from pydantic import BaseModel, Field
from typing import List

class IntegrationType(str, Enum):
    SYNCHRONOUS = "SYNCHRONOUS"
    ASYNCHRONOUS = "ASYNCHRONOUS"
    STREAMING = "STREAMING"
    CONVERSATIONAL = "CONVERSATIONAL"
    WEBSOCKET = "WEBSOCKET"
    CHUNKED = "CHUNKED"

class InboundEvent(BaseModel):
    integrationType: IntegrationType
    prompt: str

# class ModelRequest(BaseModel):
#     prompt: str
#     max_output_tokens: int = 100
#     temperature: float = 0.5

class Content(BaseModel):
    text: str


class Message(BaseModel):
    role: str
    content: List[Content]


class InferenceConfig(BaseModel):
    maxTokens: int = Field(default=512, gt=0)
    temperature: float = Field(default=0.7, ge=0.0, le=1.0)


class ModelRequest(BaseModel):
    messages: List[Message]
    inferenceConfig: InferenceConfig    
    