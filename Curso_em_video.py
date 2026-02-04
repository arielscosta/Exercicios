'''print("Olá mundo de print!")
msg="olá mundo de msg!"
print (msg)
nome = input ("Digite seu nome")
print ("É um prazer te conhecer,", nome)
n1=  int(input ("Digite um número "))
n2=  int(input ("Digite outro numero "))
s=(n1+n2)
print (f"A soma entre {n1} e {n2} vale:", s)
print ("A soma vale {}".format(s))
print (f"Os valores digitados foi: {n1} e {n2} .")
print (f"a primeira informação {n1} é", type(n1))
entrada1= int (input ("Digite um numero "))
dobro= entrada1*2
print (f"O dobro de {entrada1} é {dobro}")
triplo= entrada1*3
print (f"O triplo de {entrada1} é {triplo2}")
raiz= entrada1**(1/2)
print (f"A raiz quadrada de {entrada1} é {raiz:.2f}")'''
#Exercicio solicitado: Crie um programa que leia o nome e duas notas de um aluno, calcule a média.
#o que eu fiz: Função com loop para validar entradas e calcular a média do aluno.
def media_aluno():
    while True:
            aluno= input ("Digite o nome do aluno: ").strip() #remove espaços em branco no início e no final
            if aluno.isalpha():       
                break
            else:
                print ("Digite um nome válido.")
    while True:
        nota1= float (input ("Digite a primeira nota: ").strip())
        if nota1 >= 0 and nota1 <= 10:
            break
        else:
                print ("Digite uma nota válida entre 0 e 10.")
    while True:
        nota2= float (input ("Digite a segunda nota: ").strip())
        if nota2 >= 0 and nota2 <= 10:
            break
        else:
            print ("Digite uma nota válida entre 0 e 10.")
    media= (nota1 + nota2) / 2
    if media >5:
        print (f"Parabéns {aluno}! Você foi aprovado com média {media:.2f}.")
    else:
        print (f"Infelizmente {aluno}, você foi reprovado com média {media:.2f}.")
media_aluno() #chama a função para executar o cálculo da média do aluno


