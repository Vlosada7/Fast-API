from pydantic import BaseModel, validator


class Curso(BaseModel): # Schema
  id: int | None = None
  titulo: str
  aulas: int
  horas: int

  @validator('titulo') # Aqui para fazer a validaçao necessaria de cada parametros para criar corretamente
  def validar_titulo(cls, value):
    palavras = value.split(' ')
    if len(palavras) < 3:
      raise ValueError('O titulo deve ter no minimo 3 palavras')
    if value.islower():
      raise ValueError('O titulo deve ser capitalizado')
    return value


cursos = {
  1: Curso(id=1, titulo="Programação para Leigos", aulas = 42, horas = 56),
  2: Curso(id=2, titulo="Programação para Leigos v2", aulas = 434, horas = 562)
} #Aqui para organizaçao (dicionario {id: curso} para buscar pelo id)
