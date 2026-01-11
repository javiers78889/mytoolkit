from Application.ports.IDownloader import IDownloader
import yt_dlp
import os
from dotenv import load_dotenv
import shutil
import uuid

load_dotenv()



from Domain.models.ytdl import YtdlOptions 
from config.yt_dlp_config import yt_config

class DownloadVideo(IDownloader):

    def execute(self, url: str):
        secret_cookies = os.getenv("COOKIES")  # /etc/secrets/cookies.txt
        cookies_file = None
        video_id = str(uuid.uuid4())
        if secret_cookies and os.path.exists(secret_cookies):
            cookies_file = "/tmp/cookies.txt"
            shutil.copy(secret_cookies, cookies_file)
        options= YtdlOptions(format="bestvideo+bestaudio/best",
                             outtmpl=f"/tmp/{video_id}.%(ext)s"
                             ,noplaylist=True,
                             quiet=True,js_runtimes={"nodejs": {}},
                             cookiefile=cookies_file)
        

        config= options.setConfig()

    
        complete_url= yt_config(url=url,config=config,format="")

        return {"status":"success","message":complete_url}


       
