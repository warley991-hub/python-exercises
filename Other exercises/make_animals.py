"""
EXERCÍCIO: make_animals
Escreva uma função que cumpra esta especificação:
- L1 é uma lista de inteiros (idades) e L2 é uma lista de strings (nomes).
- L1 e L2 têm o mesmo tamanho.
- Cria e retorna uma lista de objetos Animal do mesmo tamanho de L1 e L2.
- O objeto Animal no índice i deve ter a idade de L1[i] e o nome de L2[i].
"""

class Animal(object):

  def __init__(self, age):
    self.age = age
    self.name = None

  def get_age(self):
    return self.age

  def get_name(self):
    return self.name

  def set_age(self, newage):
    self.age = newage

  def set_name(self, newname=""):
    self.name = newname

  def __str__(self):
    return "animal:" + str(self.name) + ":" + str(self.age)


def make_animals(L1, L2):
  new_list = []
  for i in range(len(L1)):
    age = L1[i]
    name = L2[i]
    a = Animal(age)
    a.set_name(name)
    new_list.append(a)
  return new_list


L1 = [2, 5, 1]
L2 = ["blobfish", "crazyant", "parafox"]
animals = make_animals(L1, L2)

print(animals)
for i in animals:
  print(i)