# Criar um sistema SSR

from fastapi import FastAPI, Depends, Request, Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from database import get_db, Usuario



app = FastAPI(title="Sistema SSR com FastAPI")


#roda o código:
#python -m uvicorn main:app --reload

templates = Jinja2Templates(directory="templates")

#Rota - metodo HHTP (get,post)

@app.get("/")
def tela_inicial(request: Request):
    return templates.TemplateResponse(
        request,
        "pag-principal.html",
        {"request": request}
    )



@app.get("/cadastro")
def tela_cadastro(request: Request):
    return templates.TemplateResponse(
        request,
        "cadastro.html",
        {"request": request}
    )


@app.get("/Login")
def tela_login(request: Request):
    return templates.TemplateResponse(
        request,
        "login.html",
        {"request": request}
    )


@app.post("/cadastro")
def fazer_cadastro(
    request: Request,
    email: str = Form(...),
    senha: str = Form(...),                                     
    db: Session = Depends(get_db)
):
    #Procurar o email no banco de dados 
    user_existente = db.query(Usuario).filter_by(email=email).first()



    if user_existente:
        return templates.TemplateResponse(
            request,
            "cadasreo.html",
            {"request": request, "erro": "Email já cadastrado."}
        )
    
    #Cria um objeto
    novo_usuario = Usuario(email=email, senha=senha)
    db.add(novo_usuario)
    db.commit()


    return RedirectResponse(url="/Login", status_code=303)



@app.post("/login")
def fazer_login(
    request: Request,
    email: str = Form(...),
    senha: str = Form(...),                                     
    db: Session = Depends(get_db)
):
    
    #verificar login
    usuario = db.query(Usuario).filter(Usuario.email == email).filter(Usuario.senha == senha).first()
    
    if usuario is None:
         return templates.TemplateResponse(
            request,    
            "login.html", 
            {"request": request, "erro": "email ou senha invalidos"}
        )
    
    response = RedirectResponse(url="/poslogin", status_code=303)

    response.set_cookie(
        key="usuario_id",
        value=str(usuario.id)
    )

    return response

#tela protegida

@app.get("/poslogin")
def tela_poslogin(request: Request, db: Session = Depends(get_db)):

    #verificar id no cookies
    usuario_id = request.cookies.get("usuario_id")

    if usuario_id is None:
        return RedirectResponse(url="/login", status_code=303)
    
    user_existente = db.query(Usuario).get(int(usuario_id))

    return templates.TemplateResponse(
        request,
        "inicio.html",
        {"request": request, "Usuario": user_existente}
    )