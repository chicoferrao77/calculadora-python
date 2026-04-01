import divisao
import multiplicar
import potencia
import raizquadrada
import soma
import subtrair

def calculadora():
    
    op = input("Escolha uma opção [1 para somar], [2 para subtrair], [3 para multiplicar], [4 para dividir], [5 para potenciacao] e [6 para radiciacao]: ")

    match op:
        case "1":
            a = float(input("Insira o valor de um numero real ou inteiro para 'a': "))
            b = float(input("Insira o valor de um numero real ou inteiro para 'b': "))
            print(f"O valor da soma foi: ", soma.somar(a,b))

        case "2":
            a = float(input("Insira o valor de um numero real ou inteiro para 'a': "))
            b = float(input("Insira o valor de um numero real ou inteiro para 'b': "))
            print(f"O valor da subtracao foi: ", subtrair.subtrair())
        

        case "3":
            a = float(input("Insira o valor de um numero real ou inteiro para 'a': "))
            b = float(input("Insira o valor de um numero real ou inteiro para 'b': "))
            print(f"O valor da multiplicacao foi: ", multiplicar.multiplicar(a, b))
       

        case "4":
            a = float(input("Insira o valor de um numero real ou inteiro para 'a': "))
            b = float(input("Insira o valor de um numero real ou inteiro para 'b': "))
            print(f"O valor da divisao foi: ", divisao.dividir(a, b))
       

        case "5":
            a = float(input("Insira o valor de um numero real ou inteiro para 'a': "))
            b = float(input("Insira o valor de um numero real ou inteiro para 'b': "))
            print(f"O valor da potencia foi: ", potencia.potencia(a, b))
        

        case "6":
            a = float(input("Insira o valor de um numero real ou inteiro para 'a': "))
            print(f"O valor da raiz foi: ", raizquadrada.raizquadrada(a))
        


