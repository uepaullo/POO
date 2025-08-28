class pessoa: 
    def __init__(self,nome,idade):

        self.nome = nome
        self.idade = idade

    def apresentar(self):
        print(f"Olá! Me chamo {self.nome} e tenho {self.idade} anos de idade")

    def fazer_aniversario(self):
        self.idade+=1
        print(f"Parabens {self.nome}! Agora voce tem {self.idade} anos de idade")



class ContaBancaria:

    def __init__(self, titular:str, saldo:float):
        self.titular = titular
        self.saldo = saldo
    
    def depositar(self, quantia:float):
        if quantia<=0:
            return Exception("Quantia deve ser maior que 0")
        self.saldo+=quantia

    def sacar(self, quantia):
        if(quantia>self.saldo):
            return Exception("Quantia deve ser menor ou igual ao saldo!")
        self.saldo-=quantia

    def exibir_saldo(self):
        print(f"Seu saldo atual é de R${self.saldo}")

class Retangulo:

    def __init__(self,  altura, largura):
        self.altura = altura
        self.largura = largura
    
    def area(self):
        print(f"A área é de {self.altura*self.largura}")

    def perimetro(self):
        print(f"O perimetro é {(self.largura*2)+(self.altura*2)}")


class Aluno:

    def __init__(self, nome:str, notas=None):
        self.notas = []
        self.nome = nome
    

    def media(self):
        print(f"a media é de {sum(self.notas)/len(self.notas)}")
    
    def adicionar_nota(self, nota):
        self.notas.append(nota)
        print(self.notas)

    def situacao(self):
        if(sum(self.notas)/len(self.notas)>=7):
            return "Aprovado"
        return "Reprovado"



    
        