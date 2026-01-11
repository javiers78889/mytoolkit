from abc import ABC, abstractmethod

class IDownloader(ABC):
    @abstractmethod
    def execute(url:str):
        pass