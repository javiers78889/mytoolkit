import yt_dlp
import os

def yt_config(url,config,format):
      with yt_dlp.YoutubeDL(config) as ydl:
            url=ydl.extract_info(url,download=True)
            file_path=ydl.prepare_filename(url)
            file_name = os.path.basename(file_path)
            server= os.getenv("ENDPOINT")
            complete_url=f"{server}/videos/{file_name}{format}"

            return complete_url