from time import sleep
from typing import Any

from fastapi import (
    Depends,
    FastAPI,
    Header,
    HTTPException,
    Path,
    Query,
    Response,
    status,
)
from models import Curso, cursos
from routes import curso_router, user_router  # Para usar as rotas que eu criei


def fake_db():
    try:
        print("Abrindo conexao com o banco de dados...")
        sleep(1)
    finally:
        print("Fechando a conexaçao com o banco de dados")
        sleep(1)


# Mudar o nome, version, descriçao nos docs da FastAPI
app = FastAPI(title='Api do curso', version='0.0.1',
              description='Uma api para estudo do FastAPI')

app.include_router(curso_router.router, tags=['cursos']) # Injetar as rotas
app.include_router(user_router.router, tags=['users']) # Injetar as rotas




# Pegar todos os cursos e melhorar a documentaçao
@app.get("/cursos", description='Retorna todo os cursos que tem na memoria', summary='Retorna todos os cursos', response_model=dict[int, Curso])
async def get_cursos(db: Any = Depends(fake_db)):  # injeçao de dependencia
    return cursos


@app.get("/cursos/{curso_id}")  # Pegar um curso especifico
async def get_curso_by_id(
    curso_id: int = Path(default=None, title="ID do curso",
                         description="Deve ser entre 1 e 2",
                         gt=0, lt=3), db: Any = Depends(fake_db)  # Parametros para facilitar e passar na documentaçao e podendo limitar o que manda e tal
):  # Passar o tipo para nao se preocupar em converte-lo para o tipo certo
    try:  # Tratar a exception
        curso = cursos[curso_id]
        return curso
    except KeyError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail='Curso nao encontrado')


# Criar um novo curso na memoria
@app.post('/cursos', status_code=status.HTTP_201_CREATED)
async def create_curso(curso: Curso, db: Any = Depends(fake_db)):
    next_id: int = max(cursos, default=0) + 1  # max em vez de len para nao repetir id depois de um delete
    curso.id = next_id
    cursos[next_id] = curso
    return curso


@app.put('/cursos/{curso_id}')  # Atualizar um curso
# Atualizar um curso
async def update_curso(curso_id: int, curso: Curso, db: Any = Depends(fake_db)):
    if curso_id in cursos:
        curso.id = curso_id
        cursos[curso_id] = curso
        return curso
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Curso nao existe")


@app.delete("/cursos/{curso_id}")
async def delete_curso(curso_id: int, db: Any = Depends(fake_db)):  # Apagar um curso
    if curso_id in cursos:
        del cursos[curso_id]
        return Response(status_code=status.HTTP_204_NO_CONTENT)
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Curso nao existe")


@app.get("/calc")
async def calc(a: int = Query(..., gt=5), b: int = Query(..., gt=10), x_geek: str = Header(default=None), c: int | None = None):  # Pra usar query e headers no params
    soma: int = a + b
    print(f"X-GEEK: {x_geek}")
    if c:
        soma = soma + c
    return {"resultado": soma}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=8000, debug=True, reload=True)
