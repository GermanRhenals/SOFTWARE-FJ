#JAIR REGALADO
#PROGRAMACION
#FASE 4 COMPONENTE PRACTICO
#2026-04-25
#213023_53


import abc
from abc import ABC, abstractmethod
import datetime

# ================= LOGS =================
LOG_FILE = "logs_fj.txt"

def log(msg):
    with open(LOG_FILE, "a") as f:
        f.write(f"[{datetime.datetime.now()}] {msg}\n")


# ================= EXCEPCIONES =================
class ErrorCliente(Exception): pass
class ErrorServicio(Exception): pass
class ErrorReserva(Exception): pass


# ================= CLASE BASE =================
class Entidad(ABC):
    @abstractmethod
    def descripcion(self):
        pass


# ================= CLIENTE =================
class Cliente(Entidad):
    def __init__(self, idc, nombre, correo):

        try:
            if not nombre or len(nombre) < 3:
                raise ErrorCliente("Nombre inválido")

            if "@" not in correo:
                raise ErrorCliente("Correo inválido")

            self.__id = idc
            self.__nombre = nombre
            self.__correo = correo

        except ErrorCliente as e:
            log(f"Error cliente: {e}")
            raise

    def descripcion(self):
        return f"{self.__nombre} ({self.__correo})"

    def get_id(self):
        return self.__id


# ================= SERVICIO =================
class Servicio(Entidad, ABC):
    def __init__(self, nombre, costo):
        self.nombre = nombre
        self.costo = costo

    @abstractmethod
    def calcular(self, horas, descuento=0, impuesto=0):
        pass


class Sala(Servicio):
    def calcular(self, horas, descuento=0, impuesto=0):
        if horas <= 0:
            raise ErrorServicio("Horas inválidas")

        base = self.costo * horas
        return base + (base * impuesto) - (base * descuento)

    def descripcion(self):
        return "Sala de reuniones"


class Equipo(Servicio):
    def calcular(self, horas, descuento=0, impuesto=0):
        if horas <= 0:
            raise ErrorServicio("Horas inválidas")

        base = (self.costo * horas) + 5000
        return base + (base * impuesto) - (base * descuento)

    def descripcion(self):
        return "Alquiler de equipos"


class Asesoria(Servicio):
    def calcular(self, horas, descuento=0, impuesto=0):
        if horas <= 0:
            raise ErrorServicio("Horas inválidas")

        base = self.costo * horas * 1.2
        return base + (base * impuesto) - (base * descuento)

    def descripcion(self):
        return "Asesoría especializada"


# ================= RESERVA =================
class Reserva:
    def __init__(self, cliente, servicio, horas):

        try:
            if cliente is None:
                raise ErrorReserva("Cliente no existe")

            if servicio is None:
                raise ErrorReserva("Servicio no existe")

            if horas <= 0:
                raise ErrorReserva("Horas inválidas")

            self.cliente = cliente
            self.servicio = servicio
            self.horas = horas
            self.estado = "Pendiente"

        except ErrorReserva as e:
            log(f"Error reserva init: {e}")
            raise

    def confirmar(self):
        self.estado = "Confirmada"

    def cancelar(self):
        self.estado = "Cancelada"

    def procesar(self, descuento=0, impuesto=0):

        try:
            try:
                costo = self.servicio.calcular(self.horas, descuento, impuesto)

            except Exception as e:
                raise ErrorReserva("Error en cálculo de reserva") from e

        except ErrorReserva as e:
            log(f"Error procesar: {e}")
            raise

        else:
            log("Reserva procesada correctamente")
            return costo

        finally:
            log("Proceso de reserva ejecutado (finally)")


# ================= SISTEMA =================
class SistemaFJ:
    def __init__(self):
        self.clientes = []
        self.servicios = []
        self.reservas = []

    def agregar_cliente(self, c):
        self.clientes.append(c)

    def agregar_servicio(self, s):
        self.servicios.append(s)

    def crear_reserva(self, c, s, h):
        r = Reserva(c, s, h)
        self.reservas.append(r)
        return r


# ================= INICIO =================
sistema = SistemaFJ()

s1 = Sala("Sala", 20000)
s2 = Equipo("Equipo", 15000)
s3 = Asesoria("Asesoria", 30000)

sistema.agregar_servicio(s1)
sistema.agregar_servicio(s2)
sistema.agregar_servicio(s3)

clientes = []


# ================= MENÚ =================
while True:

    print("\n===== SOFTWARE FJ =====")
    print("1. Crear cliente")
    print("2. Crear reserva")
    print("3. Ver reservas")
    print("4. Salir")

    op = input("Opción: ")

    try:

        # -------- CLIENTE --------
        if op == "1":
            nombre = input("Nombre: ")
            correo = input("Correo: ")

            c = Cliente(len(clientes)+1, nombre, correo)
            clientes.append(c)
            sistema.agregar_cliente(c)

            print("✔ Cliente creado")

        # -------- RESERVA --------
        elif op == "2":

            if not clientes:
                print("No hay clientes")
                continue

            print("\nClientes:")
            for i, c in enumerate(clientes):
                print(i, c.descripcion())

            try:
                idx = int(input("Cliente: "))

                if idx < 0 or idx >= len(clientes):
                    raise IndexError("Cliente no válido")

                cliente = clientes[idx]

            except Exception as e:
                log(f"Error selección cliente: {e}")
                print("Selección inválida")
                continue

            print("\nServicios:")
            print("1 Sala")
            print("2 Equipo")
            print("3 Asesoría")

            s = input("Servicio: ")

            if s == "1":
                servicio = s1
            elif s == "2":
                servicio = s2
            elif s == "3":
                servicio = s3
            else:
                print("Servicio inválido")
                continue

            try:
                horas = int(input("Horas: "))
            except:
                print("Horas inválidas")
                continue

            reserva = sistema.crear_reserva(cliente, servicio, horas)

            costo = reserva.procesar(descuento=0.1, impuesto=0.19)
            reserva.confirmar()

            print("✔ Reserva creada")
            print("💰 Costo:", costo)

        # -------- VER RESERVAS --------
        elif op == "3":
            for r in sistema.reservas:
                print(r.cliente.descripcion(), "-", r.estado)

        # -------- SALIR --------
        elif op == "4":
            print("Saliendo...")
            break

        else:
            print("Opción inválida")

    except Exception as e:
        print("Error general:", e)
        log(f"Error general: {e}")