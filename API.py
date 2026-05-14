from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["Laboral.html", "ReuniaoRH.html"],
    allot_methods=[""Laboral.html", "ReuniaoRH.html""],
    allow_headers=[""Laboral.html", "ReuniaoRH.html""],

)

@app.get("api/usuario")
def get_usuario():
    return {"email": "henri.barros01@gmail.com"}