Pasos para ejecutar
____________________________________________________________________________________

1. instalar dependencias con 

=> pip install -r requirements.txt
____________________________________________________________________________________
2. ejecutar comando  

=> uvicorn main:app --reload
____________________________________________________________________________________
3. Crear imagen de Docker 

=> docker build -t video-downloader .   
_____________________________________________________________________________________
4. Levantar el contenerdor (PWD es la ruta del proyecto,para almacenar las descargas)  


=> docker run -v ${PWD}/downloads:/tmp -p 8000:8000 video-downloader

