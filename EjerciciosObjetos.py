class UsuarioStreaming:
    def __init__(self, nombre, plan, horasVistas=0, peliculasVistas=0):
        self.nombre = nombre
        self.plan = plan
        self.horasVistas = horasVistas
        self.peliculasVistas = peliculasVistas

    def getNombre(self):
        return self.nombre

    def setNombre(self, nombre):
        self.nombre = nombre

    def getPlan(self):
        return self.plan

    def setPlan(self, plan):
        self.plan = plan

    def getHorasVistas(self):
        return self.horasVistas

    def setHorasVistas(self, horasVistas):
        self.horasVistas = horasVistas

    def getPeliculasVistas(self):
        return self.peliculasVistas

    def setPeliculasVistas(self, peliculasVistas):
        self.peliculasVistas = peliculasVistas

    def verContenido(self, horas):
        self.horasVistas += horas

    def calcularCostoMensual(self):
        if self.plan == 'Básico':
            return 19.900
        elif self.plan == 'Estándar':
            return 29.900
        elif self.plan == 'Premium':
            return 39.900

    def mostrarResumen(self):
        print(f'Nombre: {self.nombre}')
        print(f'Plan: {self.plan}')
        print(f'Horas vistas: {self.horasVistas}')
        print(f'Películas vistas: {self.peliculasVistas}')
        print(f'Costo mensual: {self.calcularCostoMensual():.2f}')
    def tipoUsuario(self):
        if self.horasVistas >= 40:
            return 'Usuario frecuente'
        else:
            return 'Usuario casual'

class Pedido:
    def __init__(self, cliente, valorPedido, costoEnvio, distanciaKm):
        self.cliente = cliente
        self.valorPedido = valorPedido
        self.costoEnvio = costoEnvio
        self.distanciaKm =distanciaKm
        
    def getCliente(self):
        return self.cliente

    def setCliente(self, cliente):
        self.cliente = cliente

    def getValorPedido(self):
        return self.valorPedido

    def setValorPedido(self, valorPedido):
        self.valorPedido = valorPedido

    def getCostoEnvio(self):
        return self.costoEnvio

    def setCostoEnvio(self, costoEnvio):
        self.costoEnvio = costoEnvio

    def getDistanciaKm(self):
        return self.distanciaKm

    def setDistanciaKm(self, distanciaKm):
        self.distanciaKm =distanciaKm

    def calcularTotal(self):
        return self.valorPedido + self.costoEnvio

    def aplicarDescuento(self):
        if self.valorPedido > 100000:
            self.valorPedido *= 0.90

    def calcularTotal(self):
        envio = self.costoEnvio

        if self.distanciaKm > 10:
            envio += envio * 0.10

        return self.valorPedido + envio

    def mostrarFactura(self):
        print(f'Factura del cliente: {self.cliente}')

        self.aplicarDescuento()

        envio = self.costoEnvio
        adicional = 0
        
        if self.distanciaKm > 10:
            adicional = envio * 0.10
            envio += adicional

        print(f'Valor del pedido: {self.valorPedido:.2f}')
        print(f'Costo de envío: {self.costoEnvio:.2f}')

        if adicional > 0:
            print(f'Costo de envío adicional: {adicional:.2f}')

        print(f'Total del pedido: {self.calcularTotal():.2f}')
        print('-' * 40)


class ReporteEmisiones:
    empresas = []

    def __init__(self, nombreEmpresa, consumoEnergia, factorEnergia):
        self.nombreEmpresa = nombreEmpresa
        self.consumoEnergia = consumoEnergia
        self.factorEnergia = factorEnergia
        ReporteEmisiones.empresas.append(self)
        
    def getConsumoEnergia(self):
        return self.consumoEnergia
    
    def setConsumoEnergia(self, consumoEnergia):
        self.consumoEnergia = consumoEnergia

    def getFactorEnergia(self):
        return self.factorEnergia
    
    def setFactorEnergia(self, factorEnergia):
        self.factorEnergia = factorEnergia
        
    def setNombreEmpresa(self, nombreEmpresa):
        self.nombreEmpresa = nombreEmpresa

    def calcularEmisionesEnergia(self):
        return self.consumoEnergia * self.factorEnergia

    def mostrarReporte(self):
        emisiones = self.calcularEmisionesEnergia()

        print(f"\nEmpresa: {self.nombreEmpresa}")
        print(f"Emisiones: {emisiones:.2f} toneladas")

        if emisiones < 10:
            print("Clasificación: Baja emision")
        elif 10 <= emisiones <= 50:
            print("Clasificación: Media emision")
        else:
            print("Clasificación: Alta emision")
            
    @classmethod
    def calcularEmisionesTotales(cls):
        total = 0
        for empresa in cls.empresas:
            total += empresa.calcularEmisionesEnergia()
        return total

while True:
    opc = int(input(' 1 = UsuarioStreaming \n 2 = Pedido \n 3 = ReporteEmisiones \n 4 = Salir \n'))
    match opc:
        case 1:
            usuario = UsuarioStreaming('Juan', 'Premium', 30, 10)
            print()
            usuario.mostrarResumen()
            print(usuario.tipoUsuario())
            usuario.verContenido(30)
            usuario.mostrarResumen()
            print(usuario.tipoUsuario()) 
        case 2:
            rappi = Pedido('Juan1', 1000000, 5000, 5)   
            rappi.mostrarFactura()
            rappi = Pedido('Juan2', 10000, 5000, 15)
            rappi.mostrarFactura()
        case 3:
            empresa1 = ReporteEmisiones('juan3', 5, 1.5)
            empresa1.mostrarReporte()
            empresa2 = ReporteEmisiones('juan4', 20, 2)
            empresa2.mostrarReporte()
            empresa3 = ReporteEmisiones('juan5', 40, 2)
            empresa3.mostrarReporte()

            print("\nEmisiones totales de todas las empresas:",
ReporteEmisiones.calcularEmisionesTotales(), "ton")

        case 4:
            print('menu terminado')
            break
        case _ :
            print('Opción inválida, intente de nuevo')

