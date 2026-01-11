from fastapi import FastAPI,Request,APIRouter
from Infrastructure.FastApi.Downloadermodel import DownloaderModel
from Presentation.controllers.Downloadercontrollers import DownloaderControllers
from Application.useCases.DownloadVIdeoUseCase import DownloadVideoUseCase
from Application.useCases.DownloadAudioUseCase import DownloadAudioUseCase
from Infrastructure.DownloadVideo.DownloadVideo import DownloadVideo
from Infrastructure.DownloadAudio.DownloadAudio import DownloadAudio
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from dotenv import load_dotenv
import os

load_dotenv()

files= os.getenv("FILES")

app=FastAPI(title="celedingo")
router=APIRouter(prefix="/celedingo")


#Limitador de peticiones
limiter= Limiter(key_func=get_remote_address)
app.state.limiter = limiter

#Cargar los archivos desde un endpoint
app.mount("/videos", StaticFiles(directory=files),name="videos")

limitante="3/minute"


#objeto de infrastructure
donwloadervideo= DownloadVideo()
downloaderaudio=DownloadAudio()

#casos de uso
downloadVideoUseCase=DownloadVideoUseCase(donwloadervideo)
downloadAudioUseCase=DownloadAudioUseCase(downloaderaudio)

#Controladores
downloadControllers=DownloaderControllers(downloadVideoUseCase,downloadAudioUseCase)


@app.exception_handler(RateLimitExceeded)
async def rate_limit_handler(request: Request, exc: RateLimitExceeded):
    return JSONResponse(
        status_code=429,
        content={"message": "Has superdado tu limite de solicitudes por minuto,espera un momento."},
    )



@router.post("/video")
@limiter.limit(limitante)
def DownloadVideo(request:Request,data:DownloaderModel):
    return JSONResponse(downloadControllers.VideoDownload(data))

@router.post("/audio")
@limiter.limit(limitante)
def DownloadAudio(request:Request,data:DownloaderModel):
    return JSONResponse(downloadControllers.AudioDownload(data))
    

app.include_router(router)