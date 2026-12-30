from time import sleep
from rich.console import Console

console = Console()

console.print(f'BMI Calculator', justify='center')
while True:
    console.print('''Menu:
    [ 1 ] - Calculate BMI.
    [ 2 ] - References.
    [ 3 ] - Exit.
    ''')
    menu = int(input('>>> '))
    if menu == 1:
        while True:
            try:
                peso = float(input('Weight (lb): '))
            except:
                console.print('INVALID DATA.')
            else:
                break
        while True:
            try:
                feet = float(input('Feet (ft): '))
            except:
                console.print('INVALID DATA.')
            else:
                break
        while True:
            try:
                inches = float(input('Inches (in): '))
            except:
                console.print('INVALID DATA.')
            else:
                break
        while True:
            try:
                idade = int(input('Age (years): '))
            except:
                console.print('INVALID DATA.')
            else:
                break
        if idade < 20:
            sexo = ' '
            while sexo not in 'MF':
                sexo = str(input('Sex (M/F): ')).strip().upper()[0]
                if sexo not in 'MF':
                    console.print('INVALID DATA.')
        altura = (feet * 12) + inches
        IMC = (peso / (altura ** 2)) * 703
        console.rule(characters='=')
        console.print(f'IMC: {IMC:.1f}', justify='center')
        if idade == 0 or idade == 1:
            if sexo == 'M':
                if idade == 0:
                    if IMC < 13.5:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 13.5 <= IMC < 14.6:
                        console.print('Classification: Thinness.', justify='center')
                    elif 14.6 <= IMC <= 18.6:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 18.6 < IMC <= 20.2:
                        console.print('Classification: At Risk of Overweight.', justify='center')
                    elif 20.2 < IMC <= 22.1:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 22.1:
                        console.print('Classification: Obesity.', justify='center')
                elif idade == 1:
                    if IMC < 13.0:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 13.0 <= IMC < 13.9:
                        console.print('Classification: Thinness.', justify='center')
                    elif 13.9 <= IMC <= 17.6:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 17.6 < IMC <= 19.1:
                        console.print('Classification: At Risk of Overweight.', justify='center')
                    elif 19.1 < IMC <= 20.9:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 20.9:
                        console.print('Classification: Obesity.', justify='center')
            elif sexo == 'F':
                if idade == 0:
                    if IMC < 12.9:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 12.9 <= IMC < 14.0:
                        console.print('Classification: Thinness.', justify='center')
                    elif 14.0 <= IMC <= 18.3:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 18.3 < IMC <= 20.0:
                        console.print('Classification: At Risk of Overweight.', justify='center')
                    elif 20.0 < IMC <= 22.0:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 22.0:
                        console.print('Classification: Obesity.', justify='center')
                elif idade == 1:
                    if IMC < 12.4:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 12.4 <= IMC < 13.4:
                        console.print('Classification: Thinness.', justify='center')
                    elif 13.4 <= IMC <= 17.3:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 17.3 < IMC <= 18.9:
                        console.print('Classification: At Risk of Overweight.', justify='center')
                    elif 18.9 <= IMC < 20.9:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 20.9:
                        console.print('Classification: Obesity.', justify='center')
            console.rule(characters='=')
            console.print(f'\033[31mATTENTION\033[m: The data used in this analysis represent an average of the indicators provided by the WHO. Furthermore, for children under 5 years of age, the WHO recommends the use of different indicators. The results provided by this program are for informational and preventive purposes only and should NOT be used as a diagnosis. To obtain a diagnosis, please consult a physician.', justify='full')
            console.rule(characters='=')
        elif 2 <= idade < 5:
            if sexo == 'M':
                if idade == 2:
                    if IMC < 12.7:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 12.7 <= IMC < 13.6:
                        console.print('Classification: Thinness.', justify='center')
                    elif 13.6 <= IMC <= 17.1:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 17.1 < IMC <= 18.6:
                        console.print('Classification: At Risk of Overweight.', justify='center')
                    elif 18.6 < IMC <= 20.3:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 20.3:
                        console.print('Classification: Obesity.', justify='center')
                elif idade == 3:
                    if IMC < 12.2:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 12.3 <= IMC < 13.2:
                        console.print('Classification: Thinness.', justify='center')
                    elif 13.2 <= IMC <= 16.8:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 16.8 < IMC <= 18.2:
                        console.print('Classification: At Risk of Overweight.', justify='center')
                    elif 18.2 < IMC <= 19.9:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 19.9:
                        console.print('Classification: Obesity.', justify='center')
                elif idade == 4:
                    if IMC < 12.0:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 12.0 <= IMC < 13.0:
                        console.print('Classification: Thinness.', justify='center')
                    elif 13.0 <= IMC <= 16.6:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 16.6 < IMC <= 18.2:
                        console.print('Classification: At Risk of Overweight.', justify='center')
                    elif 18.2 < IMC <= 20.0:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 20.0:
                        console.print('Classification: Obesity.', justify='center')
            elif sexo == 'F':
                if idade == 2:
                    if IMC < 12.3:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 12.3 <= IMC < 13.2:
                        console.print('Classification: Thinness.', justify='center')
                    elif 13.2 <= IMC <= 17.0:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 17.0 < IMC <= 18.6:
                        console.print('Classification: At Risk of Overweight.', justify='center')
                    elif 18.6 < IMC <= 20.4:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 20.4:
                        console.print('Classification: Obesity.', justify='center')
                elif idade == 3:
                    if IMC < 12.0:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 12.0 <= IMC < 13.0:
                        console.print('Classification: Thinness.', justify='center')
                    elif 13.0 <= IMC <= 16.8:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 16.8 < IMC <= 18.4:
                        console.print('Classification: At Risk of Overweight.', justify='center')
                    elif 18.4 < IMC <= 20.4:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 20.4:
                        console.print('Classification: Obesity.', justify='center')
                elif idade == 4:
                    if IMC < 11.7:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 11.7 <= IMC < 12.7:
                        console.print('Classification: Thinness.', justify='center')
                    elif 12.7 <= IMC <= 16.8:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 16.8 < IMC <= 18.7:
                        console.print('Classification: At Risk of Overweight.', justify='center')
                    elif 18.7 < IMC <= 20.8:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 20.8:
                        console.print('Classification: Obesity.', justify='center')
            console.rule(characters='=')
            console.print('\033[31mATTENTION\033[m: The data used in this analysis represent an average of the indicators provided by the WHO. Furthermore, for children under 5 years of age, the WHO recommends the use of different indicators. The results provided by this program are for informational and preventive purposes only and should NOT be used as a diagnosis. To obtain a diagnosis, please consult a physician.', justify='full')
            console.rule(characters='=')
        elif 5 <= idade <= 19:
            if sexo == 'M':
                if idade == 5:
                    if IMC < 12.1:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 12.1 <= IMC < 13.0:
                        console.print('Classification: Thinness.', justify='center')
                    elif 13.0 <= IMC <= 16.7:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 16.7 < IMC <= 18.4:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 18.4:
                        console.print('Classification: Obesity.', justify='center')
                elif idade == 6:
                    if IMC < 12.2:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 12.2 <= IMC < 13.1:
                        console.print('Classification: Thinness.', justify='center')
                    elif 13.1 <= IMC <= 16.9:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 16.9 < IMC <= 18.7:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 18.7:
                        console.print('Classification: Obesity.', justify='center')
                elif idade == 7:
                    if IMC < 12.3:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 12.3 <= IMC < 13.2:
                        console.print('Classification: Thinness.', justify='center')
                    elif 13.2 <= IMC <= 17.2:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 17.2 < IMC <= 19.3:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 19.3:
                        console.print('Classification: Obesity.', justify='center')
                elif idade == 8:
                    if IMC < 12.5:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 12.5 <= IMC < 13.4:
                        console.print('Classification: Thinness.', justify='center')
                    elif 13.4 <= IMC <= 17.6:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 17.6 < IMC <= 20.0:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 20.0:
                        console.print('Classification: Obesity.', justify='center')
                elif idade == 9:
                    if IMC < 12.7:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 12.7 <= IMC < 13.6:
                        console.print('Classification: Thinness.', justify='center')
                    elif 13.6 <= IMC <= 18.2:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 18.2 < IMC <= 20.9:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 20.9:
                        console.print('Classification: Obesity.', justify='center')
                elif idade == 10:
                    if IMC < 12.9:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 12.9 <= IMC < 13.9:
                        console.print('Classification: Thinness.', justify='center')
                    elif 13.9 <= IMC <= 18.8:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 18.8 < IMC <= 21.9:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 21.9:
                        console.print('Classification: Obesity.', justify='center')
                elif idade == 11:
                    if IMC < 13.2:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 13.2 <= IMC < 14.2:
                        console.print('Classification: Thinness.', justify='center')
                    elif 14.2 <= IMC <= 19.5:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 19.5 < IMC <= 23.0:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 23.0:
                        console.print('Classification: Obesity.', justify='center')
                elif idade == 12:
                    if IMC < 13.6:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 13.6 <= IMC < 14.7:
                        console.print('Classification: Thinness.', justify='center')
                    elif 14.7 <= IMC <= 20.3:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 20.3 < IMC <= 24.1:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 24.1:
                        console.print('Classification: Obesity.', justify='center')
                elif idade == 13:
                    if IMC < 14.0:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 14.0 <= IMC < 15.2:
                        console.print('Classification: Thinness.', justify='center')
                    elif 15.2 <= IMC <= 21.3:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 21.3 < IMC <= 25.3:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 25.3:
                        console.print('Classification: Obesity.', justify='center')
                elif idade == 14:
                    if IMC < 14.5:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 14.5 <= IMC < 15.7:
                        console.print('Classification: Thinness.', justify='center')
                    elif 15.7 <= IMC <= 22.2:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 22.2 < IMC <= 26.4:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 26.4:
                        console.print('Classification: Obesity.', justify='center')
                elif idade == 15:
                    if IMC < 14.9:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 14.9 <= IMC < 16.2:
                        console.print('Classification: Thinness.', justify='center')
                    elif 16.2 <= IMC <= 23.1:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 23.1 < IMC <= 27.4:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 27.4:
                        console.print('Classification: Obesity.', justify='center')
                elif idade == 16:
                    if IMC < 15.3:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 15.3 <= IMC < 16.7:
                        console.print('Classification: Thinness.', justify='center')
                    elif 16.7 <= IMC <= 23.9:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 23.9 < IMC <= 28.2:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 28.2:
                        console.print('Classification: Obesity.', justify='center')
                elif idade == 17:
                    if IMC < 15.6:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 15.6 <= IMC < 17.1:
                        console.print('Classification: Thinness.', justify='center')
                    elif 17.1 <= IMC <= 24.6:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 24.6 < IMC <= 28.9:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 28.9:
                        console.print('Classification: Obesity.', justify='center')
                elif idade == 18:
                    if IMC < 15.8:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 15.8 <= IMC < 17.4:
                        console.print('Classification: Thinness.', justify='center')
                    elif 17.4 <= IMC <= 25.2:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 25.2 < IMC <= 29.5:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 29.5:
                        console.print('Classification: Obesity.', justify='center')
                elif idade == 19:
                    if IMC < 15.9:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 15.9 <= IMC < 17.6:
                        console.print('Classification: Thinness.', justify='center')
                    elif 17.6 <= IMC <= 25.4:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 25.4 < IMC <= 29.7:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 29.7:
                        console.print('Classification: Obesity.', justify='center')
            elif sexo == 'F':
                if idade == 5:
                    if IMC < 11.7:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 11.7 <= IMC < 12.7:
                        console.print('Classification: Thinness.', justify='center')
                    elif 12.7 <= IMC <= 16.9:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 16.9 < IMC <= 19.0:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 19.0:
                        console.print('Classification: Obesity.', justify='center')
                elif idade == 6:
                    if IMC < 11.7:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 11.7 <= IMC < 12.7:
                        console.print('Classification: Thinness.', justify='center')
                    elif 12.7 <= IMC <= 17.1:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 17.1 < IMC <= 19.5:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 19.5:
                        console.print('Classification: Obesity.', justify='center')
                elif idade == 7:
                    if IMC < 11.8:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 11.8 <= IMC < 12.8:
                        console.print('Classification: Thinness.', justify='center')
                    elif 12.8 <= IMC <= 17.5:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 17.5 < IMC <= 20.1:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 20.1:
                        console.print('Classification: Obesity.', justify='center')
                elif idade == 8:
                    if IMC < 12.0:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 12.0 <= IMC < 13.0:
                        console.print('Classification: Thinness.', justify='center')
                    elif 13.0 <= IMC <= 18.0:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 18.0 < IMC <= 21.0:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 21.0:
                        console.print('Classification: Obesity.', justify='center')
                elif idade == 9:
                    if IMC < 12.2:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 12.2 <= IMC < 13.3:
                        console.print('Classification: Thinness.', justify='center')
                    elif 13.3 <= IMC <= 18.6:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 18.6 < IMC <= 22.0:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 22.0:
                        console.print('Classification: Obesity.', justify='center')
                elif idade == 10:
                    if IMC < 12.5:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 12.5 <= IMC < 13.6:
                        console.print('Classification: Thinness.', justify='center')
                    elif 13.6 <= IMC <= 19.4:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 19.4 < IMC <= 23.1:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 23.1:
                        console.print('Classification: Obesity.', justify='center')
                elif idade == 11:
                    if IMC < 12.9:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 12.9 <= IMC < 14.1:
                        console.print('Classification: Thinness.', justify='center')
                    elif 14.1 <= IMC <= 20.3:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 20.3 < IMC <= 24.3:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 24.3:
                        console.print('Classification: Obesity.', justify='center')
                elif idade == 12:
                    if IMC < 13.4:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 13.4 <= IMC < 14.6:
                        console.print('Classification: Thinness.', justify='center')
                    elif 14.6 <= IMC <= 21.3:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 21.3 < IMC <= 25.5:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 25.5:
                        console.print('Classification: Obesity.', justify='center')
                elif idade == 13:
                    if IMC < 13.8:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 13.8 <= IMC < 15.2:
                        console.print('Classification: Thinness.', justify='center')
                    elif 15.2 <= IMC <= 22.2:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 22.2 < IMC <= 26.7:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 26.7:
                        console.print('Classification: Obesity.', justify='center')
                elif idade == 14:
                    if IMC < 14.2:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 14.2 <= IMC < 15.7:
                        console.print('Classification: Thinness.', justify='center')
                    elif 15.7 <= IMC <= 23.1:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 23.1 < IMC <= 27.8:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 27.8:
                        console.print('Classification: Obesity.', justify='center')
                elif idade == 15:
                    if IMC < 14.5:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 14.5 <= IMC < 16.0:
                        console.print('Classification: Thinness.', justify='center')
                    elif 16.0 <= IMC <= 23.8:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 23.8 < IMC <= 28.6:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 28.6:
                        console.print('Classification: Obesity.', justify='center')
                elif idade == 16:
                    if IMC < 14.7:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 14.7 <= IMC < 16.3:
                        console.print('Classification: Thinness.', justify='center')
                    elif 16.3 <= IMC <= 24.3:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 24.3 < IMC <= 29.1:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 29.1:
                        console.print('Classification: Obesity.', justify='center')
                elif idade == 17:
                    if IMC < 14.7:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 14.7 <= IMC < 16.4:
                        console.print('Classification: Thinness.', justify='center')
                    elif 16.4<= IMC <= 24.6:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 24.6 < IMC <= 29.4:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 29.4:
                        console.print('Classification: Obesity.', justify='center')
                elif idade == 18:
                    if IMC < 14.7:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 14.7 <= IMC < 16.5:
                        console.print('Classification: Thinness.', justify='center')
                    elif 16.5 <= IMC <= 24.9:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 24.9 < IMC <= 29.6:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 29.6:
                        console.print('Classification: Obesity.', justify='center')
                elif idade == 19:
                    if IMC < 14.7:
                        console.print('Classification: Severe Thinness.', justify='center')
                    elif 14.7 <= IMC < 16.5:
                        console.print('Classification: Thinness.', justify='center')
                    elif 16.5 <= IMC <= 25.0:
                        console.print('Classification: Normal Weight.', justify='center')
                    elif 25.0 < IMC <= 29.7:
                        console.print('Classification: Overweight.', justify='center')
                    elif IMC > 29.7:
                        console.print('Classification: Obesity.', justify='center')
            console.rule(characters='=')
            console.print('\033[31mATTENTION\033[m: The data used in the analysis are an average of the indicators provided by the WHO. The results presented by this program are for informational and preventive purposes only and should NOT be used as a diagnosis. To obtain a diagnosis, please consult a physician.', justify='full')
            console.rule(characters='=')
        elif idade >= 20:
            if IMC < 18.5:
                console.print('Classification: Underweight.', justify='center')
            elif 18.5 <= IMC <= 24.99:
                console.print('Classification: Normal Weight.', justify='center')
            elif 25.0 <= 29.99:
                console.print('Classification: Overweight.', justify='center')
            elif 30.0 <= IMC <= 34.99:
                console.print('Classification: Class 1 Obesity.', justify='center')
            elif 35.0 <= IMC <= 39.99:
                console.print('Classification: Class 2 Obesity.', justify='center')
            elif IMC >= 40.0:
                console.print('Classification: Class 3 Obesity.', justify='center')
            console.rule(characters='=')
            console.print('\033[31mATTENTION\033[m: The data used in the analysis are an average of the indicators provided by the WHO. The results presented by this program are for informational and preventive purposes only and should NOT be used as a diagnosis. To obtain a diagnosis, please consult a physician.', justify='full')
            console.rule(characters='=')
    elif menu == 2:
        console.print('''REFERENCES:
WORLD HEALTH ORGANIZATION (WHO). Body mass index-for-age (BMI-for-age). Geneva: WHO, [s. d.]. Available at: https://www.who.int/toolkits/child-growth-standards/standards/body-mass-index-for-age-bmi-for-age. Accessed: Dec. 23, 2026.

WORLD HEALTH ORGANIZATION (WHO). BMI-for-age (5–19 years). Geneva: WHO, [s. d.]. Available at: https://www.who.int/tools/growth-reference-data-for-5to19-years/indicators/bmi-for-age. Accessed: Dec. 23, 2026.

WORLD HEALTH ORGANIZATION (WHO). Obesity: preventing and managing the global epidemic. Geneva: WHO, 2000. (WHO Technical Report Series, 894). Available at: https://iris.who.int/handle/10665/42330. Accessed: Dec. 23, 2026.
        ''', justify='full')
    elif menu == 3:
        console.print('Thank you for using this program.')
        sleep(0.5)
        break
    else:
        console.print('INVALID OPTION. TRY AGAIN.')
console.print('Program finished.')
