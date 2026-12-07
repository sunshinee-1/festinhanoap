nome= input("digite seu nome")
idade= int(input("digite sua idade"))
altura= float(input("digite sua altura"))
sexo= input("digite M para masculino e F para feminino")
 
ehMaior = idade >= 18
ehAlto = altura >= 1.70


podeEntrar = ehMaior && ehAlto


if ehMaior:
      if ehHomen:
            if ehAlto:
                   print("Homem,pode entrar.") 
            else:
              print("homem menor que 1.70 nao pode entrar")
 
