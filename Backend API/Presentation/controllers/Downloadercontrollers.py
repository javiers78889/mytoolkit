
from Infrastructure.FastApi.Downloadermodel import DownloaderModel
from Application.useCases.DownloadVIdeoUseCase import DownloadVideoUseCase
from Application.useCases.DownloadAudioUseCase import DownloadAudioUseCase



class DownloaderControllers:
    def __init__(self,downloadVideoUseCase:DownloadVideoUseCase,downloadAudioUseCase:DownloadAudioUseCase):
        self.downloadVideoUseCase=downloadVideoUseCase
        self.downloadAudiouseCase= downloadAudioUseCase

    def VideoDownload(self,data:DownloaderModel):
        url= data.url
        return self.downloadVideoUseCase.execute(url=url)
    def AudioDownload(self,data:DownloaderModel):
        url= data.url
        return self.downloadAudiouseCase.execute(url=url)

