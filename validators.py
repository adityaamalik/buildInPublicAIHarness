from pydantic import BaseModel, HttpUrl, ConfigDict, Field
from typing import Literal

class NavigateArguments(BaseModel):
    url: HttpUrl
    model_config = ConfigDict(extra="forbid")

class ScrollDownArguments(BaseModel):
    pixels: int = Field(strict=True, ge=1, le=2000)
    model_config = ConfigDict(extra="forbid")

class TakeScreenshotArguments(BaseModel):
    filename: str = Field(min_length=1, max_length=100, pattern=r"^[a-zA-Z0-9_-]+$")
    model_config = ConfigDict(extra="forbid")

class ReadPdfArguments(BaseModel):
    document_path: str
    model_config = ConfigDict(extra="forbid")

class ListPdfsArguments(BaseModel):
    directory_path: Literal["candidates", "jobs"]
    model_config = ConfigDict(extra="forbid")

available_validators = {
    "navigate": NavigateArguments,
    "scroll_down": ScrollDownArguments,
    "take_screenshot": TakeScreenshotArguments,
    "read_pdf": ReadPdfArguments,
    "list_pdfs": ListPdfsArguments
}