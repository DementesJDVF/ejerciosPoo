class IMC:
    def __init__(self, nombre, estatura, peso, edad):
        self.nombre = nombre
        self.estatura = estatura
        self.peso = peso
        self.edad = edad

    def calcular_IMC(self):
        return self.peso / (self.estatura ** 2)

    def validar_IMC(self):
        print("hola ",self.nombre," estas en: ")
        IMC = self.calcular_IMC()
        if IMC < 18.5:
            print('Bajo Peso muesto de hambre')
        elif 18.5 <= IMC <= 25:
            print( 'Normal tas bien ')
        elif 25 < IMC <= 30:
            print( 'Sobrepeso come con cuidado')
        elif 30 < IMC < 35:
            print( 'Obesidad, ve al gym')

nombre = input('Introduce su nombre: ')
estatura = float(input('Introduce su estatura en metros: '))
peso = float(input('Introduce su peso en kilogramos: '))
edad = int(input('Introduce su edad: '))
persona = IMC(nombre,estatura,peso,edad )
print(persona.calcular_IMC())   
persona.validar_IMC()
