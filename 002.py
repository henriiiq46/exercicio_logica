"""
Um funcionario de uma empresa recebe um aumento salario anualmente.

sabe-se que:
Esse funcionario foi contratado em 1995 , com o slario inicial de R$ 1.000,00.
Em 1996, o salario foi aumentado em 1,5% sobre o salario do ano anterior. 
A partir de 1997, os aumentos salariais sempre corresponde ao dobro de percentual do ano.

Faça um programa que determine o salario atual dese funcionario.
Após concluir isto, altere o programa que o usuario
digite o salario inicial do
funcionario e o percentual de aumento para cada ano 


"""
salario=float(input("Digite o salario inicial do funcionario(R$)"))
percentual=float(input("Digite o percentual do aumento inicial(%):"))
ano_inicial= 1995]ano_final=int(input("Digite o ano final para o calculo:"))
for ano in range(ano_inicial+1, ano_final +1):
    