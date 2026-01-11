from Application.ports.IDownloader import IDownloader
import os
import shutil
import uuid
from Domain.models.ytdl import YtdlOptions 
from config.yt_dlp_config import yt_config

class DownloadAudio(IDownloader):

    def execute(self, url: str):
        secret_cookies = os.getenv("COOKIES")  # /etc/secrets/cookies.txt
        cookies_file = None
        video_id = str(uuid.uuid4())
        if secret_cookies and os.path.exists(secret_cookies):
            cookies_file = "/tmp/cookies.txt"
            shutil.copy(secret_cookies, cookies_file)
        options= YtdlOptions(format="bestaudio/best",
                             outtmpl=f"/tmp/{video_id}"
                             ,noplaylist=True,
                             quiet=True,js_runtimes={"node": {}},
                             cookiefile=cookies_file,
                            postprocessors=[{
                            'key': 'FFmpegExtractAudio',
                            'preferredcodec': 'mp3',
                            'preferredquality': '192',
                            }])
        
        config= options.setConfig()


        #Procedemos a descargar
        complete_url=yt_config(url=url,config=config,format=".mp3")
    
      

        return {"status":"success","message":complete_url}



       
