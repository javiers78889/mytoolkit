from pydantic import BaseModel


class DownloaderModel(BaseModel):
    url:str