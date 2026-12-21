from fastapi import FastAPI

app = FastAPI()


@app.get("/msg")
async def message():
    return {"msg": "first call with FastAPI"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app", host="127.0.0.1", port=8000, log_level="info", reload=True
    )  # Para acessar atraves da minha rede wifi eu mudo o host para 0.0.0.0, assim é possivel acessar pelo meu celular por exemplo
