class Animal:
    def fazer_som(self):
        print("O Animal faz um som.")

class Cachorro(Animal):
    def fazer_som(self):
       print("Au Au!")

class Gato(Animal):
    def fazer_som(self):
        print("Miau!")

class Leao(Animal):
    def fazer_som(self):
        print("Roar!")


animais = [Cachorro(),Gato(),Leao()]

for animal in animais:
    animal.fazer_som()



    