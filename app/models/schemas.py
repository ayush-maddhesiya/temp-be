from pydantic import BaseModel
from typing import List, Optional

class TemplateRequest(BaseModel):
    prompt: str

class Message(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    messages: List[Message]

class FileItem(BaseModel):
    name: str
    type: str  # 'file' or 'folder'
    content: Optional[str] = None
    children: Optional[List['FileItem']] = None

class SaveProjectRequest(BaseModel):
    projectName: str
    files: List[FileItem]

class LoginRequest(BaseModel):
    username: str
    password: str

class RegisterRequest(BaseModel):
    username: str
    password: str