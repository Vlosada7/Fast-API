# Visa recriar o que tem no main para mostrar como deveria ser organizado corretamente por isso vai repetir as funçoes

from fastapi import APIRouter

router = APIRouter()

@router.get("/usuarios")
async def get_users():
  return {"msg": "retornando usuarios"}