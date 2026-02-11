# Boas práticas, módulo para indicar o tipo de dado esperado
# Type são boas práticas mas não regras rígidas
from typing import Final

string: str = "Python"
inteiro: int = 20
ponto_flutuante: float = 3.14
booleano: bool = True
lista: list = [1,2,3,4,5,6,7,8]
lista_numeros: list[int] = [1,2]

# Não existem constantes em python
# PEP8 - Convenção para indicar uma constante é usar letras maiúcsculas

MAX_TENTATIVAS: Final[int]=5