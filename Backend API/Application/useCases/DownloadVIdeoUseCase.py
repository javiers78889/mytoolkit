from Application.ports.IDownloader import IDownloader

class DownloadVideoUseCase(IDownloader):
    def __init__(self,download:IDownloader):
        self.download= download
    
    def execute(self,url:str):

        try:
            response=self.download.execute(url=url)
            return response
        except Exception as e:
            return {"status":"error","message": str(e)}

         