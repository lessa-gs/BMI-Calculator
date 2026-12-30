from time import sleep
from rich.console import Console

console = Console()

console.print(f'Calculadora de IMC', justify='center')
while True:
    console.print('''Menu:
    [ 1 ] - Calcular IMC.
    [ 2 ] - Referências.
    [ 3 ] - Sair.
    ''')
    menu = int(input('>>> '))
    if menu == 1:
        while True:
            try:
                peso = input('Peso (Kg): ').replace(',', '.')
                peso = float(peso)
            except:
                console.print('DADO INVÁLIDO.')
            else:
                break
        while True:
            try:
                altura = input('Altura (m): ').replace(',', '.')
                altura = float(altura)
            except:
                console.print('DADO INVÁLIDO.')
            else:
                break
        while True:
            try:
                idade = int(input('Idade (anos): '))
            except:
                console.print('DADO INVÁLIDO.')
            else:
                break
        if idade < 20:
            sexo = ' '
            while sexo not in 'MF':
                sexo = str(input('Sexo (M/F): ')).strip().upper()[0]
                if sexo not in 'MF':
                    console.print('DADO INVÁLIDO.')
        IMC = peso / (altura ** 2)
        console.rule(characters='=')
        console.print(f'IMC: {IMC:.1f}', justify='center')
        if idade == 0 or idade == 1:
            if sexo == 'M':
                if idade == 0:
                    if IMC < 13.5:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 13.5 <= IMC < 14.6:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 14.6 <= IMC <= 18.6:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 18.6 < IMC <= 20.2:
                        console.print('Classificação: Risco de sobrepeso.', justify='center')
                    elif 20.2 < IMC <= 22.1:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 22.1:
                        console.print('Classificação: Obesidade.', justify='center')
                elif idade == 1:
                    if IMC < 13.0:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 13.0 <= IMC < 13.9:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 13.9 <= IMC <= 17.6:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 17.6 < IMC <= 19.1:
                        console.print('Classificação: Risco de sobrepeso.', justify='center')
                    elif 19.1 < IMC <= 20.9:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 20.9:
                        console.print('Classificação: Obesidade.', justify='center')
            elif sexo == 'F':
                if idade == 0:
                    if IMC < 12.9:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 12.9 <= IMC < 14.0:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 14.0 <= IMC <= 18.3:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 18.3 < IMC <= 20.0:
                        console.print('Classificação: Risco de sobrepeso.', justify='center')
                    elif 20.0 < IMC <= 22.0:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 22.0:
                        console.print('Classificação: Obesidade.', justify='center')
                elif idade == 1:
                    if IMC < 12.4:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 12.4 <= IMC < 13.4:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 13.4 <= IMC <= 17.3:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 17.3 < IMC <= 18.9:
                        console.print('Classificação: Risco de sobrepeso.', justify='center')
                    elif 18.9 <= IMC < 20.9:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 20.9:
                        console.print('Classificação: Obesidade.', justify='center')
            console.rule(characters='=')
            console.print(f'\033[31mATENÇÃO\033[m: Os dados utilizados na análise são uma média dos indicadores fornecidos pela OMS. Além disso, para crianças menores de 5 anos, a OMS recomenda o uso de outros indicadores. O resultado apresentado por esse programa tem caráter informativo e preventivo e NÃO deve ser usado como diagnóstico. Para obter um diagnóstico, procure um médico.', justify='full')
            console.rule(characters='=')
        elif 2 <= idade < 5:
            if sexo == 'M':
                if idade == 2:
                    if IMC < 12.7:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 12.7 <= IMC < 13.6:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 13.6 <= IMC <= 17.1:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 17.1 < IMC <= 18.6:
                        console.print('Classificação: Risco de sobrepeso.', justify='center')
                    elif 18.6 < IMC <= 20.3:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 20.3:
                        console.print('Classificação: Obesidade.', justify='center')
                elif idade == 3:
                    if IMC < 12.2:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 12.3 <= IMC < 13.2:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 13.2 <= IMC <= 16.8:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 16.8 < IMC <= 18.2:
                        console.print('Classificação: Risco de sobrepeso.', justify='center')
                    elif 18.2 < IMC <= 19.9:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 19.9:
                        console.print('Classificação: Obesidade.', justify='center')
                elif idade == 4:
                    if IMC < 12.0:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 12.0 <= IMC < 13.0:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 13.0 <= IMC <= 16.6:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 16.6 < IMC <= 18.2:
                        console.print('Classificação: Risco de sobrepeso.', justify='center')
                    elif 18.2 < IMC <= 20.0:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 20.0:
                        console.print('Classificação: Obesidade.', justify='center')
            elif sexo == 'F':
                if idade == 2:
                    if IMC < 12.3:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 12.3 <= IMC < 13.2:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 13.2 <= IMC <= 17.0:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 17.0 < IMC <= 18.6:
                        console.print('Classificação: Risco de sobrepeso.', justify='center')
                    elif 18.6 < IMC <= 20.4:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 20.4:
                        console.print('Classificação: Obesidade.', justify='center')
                elif idade == 3:
                    if IMC < 12.0:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 12.0 <= IMC < 13.0:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 13.0 <= IMC <= 16.8:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 16.8 < IMC <= 18.4:
                        console.print('Classificação: Risco de sobrepeso.', justify='center')
                    elif 18.4 < IMC <= 20.4:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 20.4:
                        console.print('Classificação: Obesidade.', justify='center')
                elif idade == 4:
                    if IMC < 11.7:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 11.7 <= IMC < 12.7:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 12.7 <= IMC <= 16.8:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 16.8 < IMC <= 18.7:
                        console.print('Classificação: Risco de sobrepeso.', justify='center')
                    elif 18.7 < IMC <= 20.8:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 20.8:
                        console.print('Classificação: Obesidade.', justify='center')
            console.rule(characters='=')
            console.print('\033[31mATENÇÃO\033[m: Os dados utilizados na análise são uma média dos indicadores fornecidos pela OMS. Além disso, para crianças menores de 5 anos, a OMS recomenda o uso de outros indicadores. O resultado apresentado por esse programa tem caráter informativo e preventivo e NÃO deve ser usado como diagnóstico. Para obter um diagnóstico, procure um médico.', justify='full')
            console.rule(characters='=')
        elif 5 <= idade <= 19:
            if sexo == 'M':
                if idade == 5:
                    if IMC < 12.1:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 12.1 <= IMC < 13.0:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 13.0 <= IMC <= 16.7:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 16.7 < IMC <= 18.4:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 18.4:
                        console.print('Classificação: Obesidade.', justify='center')
                elif idade == 6:
                    if IMC < 12.2:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 12.2 <= IMC < 13.1:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 13.1 <= IMC <= 16.9:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 16.9 < IMC <= 18.7:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 18.7:
                        console.print('Classificação: Obesidade.', justify='center')
                elif idade == 7:
                    if IMC < 12.3:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 12.3 <= IMC < 13.2:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 13.2 <= IMC <= 17.2:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 17.2 < IMC <= 19.3:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 19.3:
                        console.print('Classificação: Obesidade.', justify='center')
                elif idade == 8:
                    if IMC < 12.5:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 12.5 <= IMC < 13.4:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 13.4 <= IMC <= 17.6:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 17.6 < IMC <= 20.0:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 20.0:
                        console.print('Classificação: Obesidade.', justify='center')
                elif idade == 9:
                    if IMC < 12.7:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 12.7 <= IMC < 13.6:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 13.6 <= IMC <= 18.2:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 18.2 < IMC <= 20.9:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 20.9:
                        console.print('Classificação: Obesidade.', justify='center')
                elif idade == 10:
                    if IMC < 12.9:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 12.9 <= IMC < 13.9:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 13.9 <= IMC <= 18.8:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 18.8 < IMC <= 21.9:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 21.9:
                        console.print('Classificação: Obesidade.', justify='center')
                elif idade == 11:
                    if IMC < 13.2:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 13.2 <= IMC < 14.2:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 14.2 <= IMC <= 19.5:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 19.5 < IMC <= 23.0:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 23.0:
                        console.print('Classificação: Obesidade.', justify='center')
                elif idade == 12:
                    if IMC < 13.6:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 13.6 <= IMC < 14.7:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 14.7 <= IMC <= 20.3:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 20.3 < IMC <= 24.1:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 24.1:
                        console.print('Classificação: Obesidade.', justify='center')
                elif idade == 13:
                    if IMC < 14.0:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 14.0 <= IMC < 15.2:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 15.2 <= IMC <= 21.3:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 21.3 < IMC <= 25.3:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 25.3:
                        console.print('Classificação: Obesidade.', justify='center')
                elif idade == 14:
                    if IMC < 14.5:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 14.5 <= IMC < 15.7:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 15.7 <= IMC <= 22.2:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 22.2 < IMC <= 26.4:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 26.4:
                        console.print('Classificação: Obesidade.', justify='center')
                elif idade == 15:
                    if IMC < 14.9:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 14.9 <= IMC < 16.2:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 16.2 <= IMC <= 23.1:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 23.1 < IMC <= 27.4:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 27.4:
                        console.print('Classificação: Obesidade.', justify='center')
                elif idade == 16:
                    if IMC < 15.3:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 15.3 <= IMC < 16.7:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 16.7 <= IMC <= 23.9:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 23.9 < IMC <= 28.2:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 28.2:
                        console.print('Classificação: Obesidade.', justify='center')
                elif idade == 17:
                    if IMC < 15.6:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 15.6 <= IMC < 17.1:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 17.1 <= IMC <= 24.6:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 24.6 < IMC <= 28.9:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 28.9:
                        console.print('Classificação: Obesidade.', justify='center')
                elif idade == 18:
                    if IMC < 15.8:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 15.8 <= IMC < 17.4:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 17.4 <= IMC <= 25.2:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 25.2 < IMC <= 29.5:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 29.5:
                        console.print('Classificação: Obesidade.', justify='center')
                elif idade == 19:
                    if IMC < 15.9:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 15.9 <= IMC < 17.6:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 17.6 <= IMC <= 25.4:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 25.4 < IMC <= 29.7:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 29.7:
                        console.print('Classificação: Obesidade.', justify='center')
            elif sexo == 'F':
                if idade == 5:
                    if IMC < 11.7:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 11.7 <= IMC < 12.7:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 12.7 <= IMC <= 16.9:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 16.9 < IMC <= 19.0:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 19.0:
                        console.print('Classificação: Obesidade.', justify='center')
                elif idade == 6:
                    if IMC < 11.7:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 11.7 <= IMC < 12.7:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 12.7 <= IMC <= 17.1:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 17.1 < IMC <= 19.5:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 19.5:
                        console.print('Classificação: Obesidade.', justify='center')
                elif idade == 7:
                    if IMC < 11.8:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 11.8 <= IMC < 12.8:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 12.8 <= IMC <= 17.5:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 17.5 < IMC <= 20.1:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 20.1:
                        console.print('Classificação: Obesidade.', justify='center')
                elif idade == 8:
                    if IMC < 12.0:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 12.0 <= IMC < 13.0:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 13.0 <= IMC <= 18.0:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 18.0 < IMC <= 21.0:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 21.0:
                        console.print('Classificação: Obesidade.', justify='center')
                elif idade == 9:
                    if IMC < 12.2:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 12.2 <= IMC < 13.3:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 13.3 <= IMC <= 18.6:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 18.6 < IMC <= 22.0:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 22.0:
                        console.print('Classificação: Obesidade.', justify='center')
                elif idade == 10:
                    if IMC < 12.5:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 12.5 <= IMC < 13.6:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 13.6 <= IMC <= 19.4:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 19.4 < IMC <= 23.1:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 23.1:
                        console.print('Classificação: Obesidade.', justify='center')
                elif idade == 11:
                    if IMC < 12.9:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 12.9 <= IMC < 14.1:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 14.1 <= IMC <= 20.3:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 20.3 < IMC <= 24.3:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 24.3:
                        console.print('Classificação: Obesidade.', justify='center')
                elif idade == 12:
                    if IMC < 13.4:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 13.4 <= IMC < 14.6:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 14.6 <= IMC <= 21.3:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 21.3 < IMC <= 25.5:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 25.5:
                        console.print('Classificação: Obesidade.', justify='center')
                elif idade == 13:
                    if IMC < 13.8:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 13.8 <= IMC < 15.2:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 15.2 <= IMC <= 22.2:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 22.2 < IMC <= 26.7:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 26.7:
                        console.print('Classificação: Obesidade.', justify='center')
                elif idade == 14:
                    if IMC < 14.2:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 14.2 <= IMC < 15.7:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 15.7 <= IMC <= 23.1:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 23.1 < IMC <= 27.8:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 27.8:
                        console.print('Classificação: Obesidade.', justify='center')
                elif idade == 15:
                    if IMC < 14.5:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 14.5 <= IMC < 16.0:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 16.0 <= IMC <= 23.8:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 23.8 < IMC <= 28.6:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 28.6:
                        console.print('Classificação: Obesidade.', justify='center')
                elif idade == 16:
                    if IMC < 14.7:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 14.7 <= IMC < 16.3:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 16.3 <= IMC <= 24.3:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 24.3 < IMC <= 29.1:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 29.1:
                        console.print('Classificação: Obesidade.', justify='center')
                elif idade == 17:
                    if IMC < 14.7:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 14.7 <= IMC < 16.4:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 16.4<= IMC <= 24.6:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 24.6 < IMC <= 29.4:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 29.4:
                        console.print('Classificação: Obesidade.', justify='center')
                elif idade == 18:
                    if IMC < 14.7:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 14.7 <= IMC < 16.5:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 16.5 <= IMC <= 24.9:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 24.9 < IMC <= 29.6:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 29.6:
                        console.print('Classificação: Obesidade.', justify='center')
                elif idade == 19:
                    if IMC < 14.7:
                        console.print('Classificação: Magreza grave.', justify='center')
                    elif 14.7 <= IMC < 16.5:
                        console.print('Classificação: Magreza.', justify='center')
                    elif 16.5 <= IMC <= 25.0:
                        console.print('Classificação: Peso normal.', justify='center')
                    elif 25.0 < IMC <= 29.7:
                        console.print('Classificação: Sobrepeso.', justify='center')
                    elif IMC > 29.7:
                        console.print('Classificação: Obesidade.', justify='center')
            console.rule(characters='=')
            console.print('\033[31mATENÇÃO\033[m: Os dados utilizados na análise são uma média dos indicadores fornecidos pela OMS. O resultado apresentado por esse programa tem caráter informativo e preventivo e NÃO deve ser usado como diagnóstico. Para obter um diagnóstico, procure um médico.', justify='full')
            console.rule(characters='=')
        elif 20 <= idade <= 59:
            if IMC < 18.5:
                console.print('Classificação: Abaixo do peso.', justify='center')
            elif 18.5 <= IMC <= 24.99:
                console.print('Classificação: Peso normal.', justify='center')
            elif 25.0 <= 29.99:
                console.print('Classificação: Sobrepeso.', justify='center')
            elif 30.0 <= IMC <= 34.99:
                console.print('Classificação: Obesidade grau I.', justify='center')
            elif 35.0 <= IMC <= 39.99:
                console.print('Classificação: Obesidade grau II.', justify='center')
            elif IMC >= 40.0:
                console.print('Classificação: Obesidade grau III.', justify='center')
            console.rule(characters='=')
            console.print('\033[31mATENÇÃO\033[m: Os dados utilizados na análise são os indicadores obtidos pelo Ministério da Saúde. O resultado apresentado por esse programa tem caráter informativo e preventivo e NÃO deve ser usado como diagnóstico. Para obter um diagnóstico, procure um médico.', justify='full')
            console.rule(characters='=')
        elif idade >= 60:
            if IMC <= 22.0:
                console.print('Classificação: Baixo peso.', justify='center')
            elif 22.0 < IMC < 27.0:
                console.print('Classificação: Peso normal.', justify='center')
            elif IMC >= 27.0:
                console.print('Classificação: Sobrepeso.', justify='center')
            console.rule(characters='=')
            console.print('\033[31mATENÇÃO\033[m: Os dados utilizados na análise são os indicadores obtidos pelo Ministério da Saúde. O resultado apresentado por esse programa tem caráter informativo e preventivo e NÃO deve ser usado como diagnóstico. Para obter um diagnóstico, procure um médico.', justify='full')
            console.rule(characters='=')
    elif menu == 2:
        console.print('''REFERÊNCIAS:
WORLD HEALTH ORGANIZATION (WHO). **Body mass index-for-age (BMI-for-age)**. Geneva: WHO, [s. d.]. Disponível em: https://www.who.int/toolkits/child-growth-standards/standards/body-mass-index-for-age-bmi-for-age. Acesso em: 23 dez. 2026.

WORLD HEALTH ORGANIZATION (WHO). **BMI-for-age (5–19 years)**. Geneva: WHO, [s. d.]. Disponível em: https://www.who.int/tools/growth-reference-data-for-5to19-years/indicators/bmi-for-age. Acesso em: 23 dez. 2026.

BRASIL. Ministério da Saúde. Secretaria de Ciência, Tecnologia, Inovação e Insumos Estratégicos em Saúde. **Portaria SCTIE/MS nº 53, de 11 de novembro de 2020**. Aprova o Protocolo Clínico e Diretrizes Terapêuticas de Sobrepeso e Obesidade em Adultos. Brasília, DF: Ministério da Saúde, 2020. Disponível em: https://www.gov.br/conitec/pt-br/midias/consultas/relatorios/2020/20201113_relatorio_pcdt_567_sobrepeso_e_obesidade_em_adultos.pdf. Acesso em: 23 dez. 2026.

BRASIL. Ministério da Saúde. Secretaria de Atenção à Saúde. Departamento de Atenção Básica. **Protocolos do Sistema de Vigilância Alimentar e Nutricional – SISVAN na assistência à saúde**. Brasília, DF: Ministério da Saúde, 2008. 61 p. (Série B. Textos Básicos de Saúde). Disponível em: https://bvsms.saude.gov.br/bvs/publicacoes/protocolo_sistema_vigilancia_alimnetar.pdf. Acesso em: 23 dez. 2026.
        ''', justify='full')
    elif menu == 3:
        console.print('Agradecemos por usar este programa.')
        sleep(0.5)
        break

    else:
        console.print('OPÇÃO INVÁLIDA. TENTE NOVAMENTE.')
console.print('Programa finalizado.')
