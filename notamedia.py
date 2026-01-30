#variaveis
nome=''
nota1=0.0
nota2=0.0
nota3=0.0
nota4=0.0
media=0.0
#Entradas
nome=str(input("digite o nome do aluno: "))
nota1=float(input("Digite a primeira nota: "))
nota2=float(input("Digite a segunda nota: "))
nota3=float(input("Digite a terceira nota: "))
nota4=float(input("Digite a quarta nota: "))
#Processamento
media=(nota1+nota2+nota3+nota4)/4
#Saída
if (media>=7):
 print(f"A nota média do aluno {nome} é {media}, aluno está aprovado")
else: 
 print(f"A nota média do aluno {nome} é {media}, aluno está reprovado")
 