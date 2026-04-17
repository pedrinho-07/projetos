cargo = (input('qual é o seu cargo ')).strip().lower()
def f(salario, aumento):
    return salario * aumento
salario = float(input("qual é seu salário?"))

if cargo == "junior":
        novo = f(salario, 1.05)
elif cargo == "pleno":
        novo = f(salario, 1.10)
elif cargo == "senior":
        novo = f(salario, 1.15)
else: 
    exit()
print("o teu novo salario é {:.2f}".format(novo))