from Application.ports.IDownloader import IDownloader

class DownloadAudioUseCase(IDownloader):
    def __init__(self,download:IDownloader):
        self.download= download
    
    def execute(self,url:str):

        try:
            response=self.download.execute(url=url)
            return response
        except Exception as e:
            return {"status":"error","message": "Verifique el enlace,No se pudo descargar el audio"}

         