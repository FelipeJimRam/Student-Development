from abc import ABC, abstractmethod
from datetime import datetime


# 1. MODELO DE DATOS (Entidad que transporta la información de la noticia)
class Noticia:
    """Representa una noticia generada por un reportero."""

    def __init__(self, titular: str, contenido: str, reportero: str, categoria: str):
        self.titular = titular
        self.contenido = contenido
        self.reportero = reportero
        self.categoria = categoria
        self.hora = datetime.now().strftime("%H:%M:%S")


# 2. INTERFACES DEL PATRÓN OBSERVER (Contratos abstractos)
class Observador(ABC):
    """Interfaz que deben implementar todos los canales suscriptores."""

    @abstractmethod
    def actualizador(self, noticia: Noticia) -> None:
        """Método invocado automáticamente cuando el Sujeto publica una noticia."""
        pass


class Sujeto(ABC):
    """Interfaz que define las operaciones de gestión de suscripciones."""

    @abstractmethod
    def agregar_observador(self, observador: Observador) -> None:
        """Registra un nuevo canal para recibir notificaciones."""
        pass

    @abstractmethod
    def eliminar_observador(self, observador: Observador) -> None:
        """Da de baja un canal para que deje de recibir notificaciones."""
        pass  

    @abstractmethod
    def notificar_observadores(self) -> None:
        """Recorre la lista de suscriptores y les envía la última actualización."""
        pass


# 3. SUJETO CONCRETO (Núcleo central 'Noticias' de la Figura 1)
class Noticiero(Sujeto):
    """Central de noticias que recibe reportes y los difunde a los canales activos."""

    def __init__(self, nombre_agencia: str):
        self.nombre_agencia = nombre_agencia
        self._observadores: list[Observador] = []
        self._ultima_noticia: Noticia | None = None

    def agregar_observador(self, observador: Observador) -> None:
        if observador not in self._observadores:
            self._observadores.append(observador)
            print(f"[SISTEMA] Suscriptor agregado!: {observador.__class__.__name__}")

    def eliminar_observador(self, observador: Observador) -> None:
        if observador in self._observadores:
            self._observadores.remove(observador)
            print(f"[SISTEMA] Suscriptor eliminado!: {observador.__class__.__name__}")

    def notificar_observadores(self) -> None:
        # Difusión polimórfica: no importa qué canal sea, todos responden a actualizador()
        if self._ultima_noticia is not None:
            for observador in self._observadores:
                observador.actualizador(self._ultima_noticia)

    def publicar_noticia(self, noticia: Noticia) -> None:
        """Almacena la noticia entrante y dispara la notificación automática."""
        self._ultima_noticia = noticia
        print(f"\n>>> [{self.nombre_agencia}] Nueva noticia recibida de {noticia.reportero} ({noticia.hora}) <<<")
        self.notificar_observadores()


# 4. EMISORES DE INFORMACIÓN (Los 4 Reporteros de la Figura 1)
class Reportero:
    """Representa a un periodista que envía noticias a la agencia central."""

    def __init__(self, nombre: str, especialidad: str):
        self.nombre = nombre
        self.especialidad = especialidad

    def enviar_noticia(self, agencia: Noticiero, titular: str, contenido: str) -> None:
        """Crea el objeto Noticia y lo entrega al Sujeto sin conocer los canales finales."""
        noticia = Noticia(titular, contenido, self.nombre, self.especialidad)
        agencia.publicar_noticia(noticia)


# 5. OBSERVADORES CONCRETOS (Las 3 salidas de la Figura 1)
class CanalTV(Observador):
    """Salida 1: Canal de Noticias de Televisión."""

    def __init__(self, nombre_canal: str):
        self.nombre_canal = nombre_canal

    def actualizador(self, noticia: Noticia) -> None:
        print(f"  [TV - {self.nombre_canal}] CINTILLO EN VIVO ({noticia.categoria.upper()}): "
              f"'{noticia.titular}' | Informa: {noticia.reportero}")


class PaginaWeb(Observador):
    """Salida 2: Portal Web de Noticias."""

    def __init__(self, dominio: str):
        self.dominio = dominio

    def actualizador(self, noticia: Noticia) -> None:
        print(f"  [WEB - {self.dominio}] Artículo publicado [{noticia.hora}]: "
              f"'{noticia.titular}' -> {noticia.contenido}")


class AppMovil(Observador):
    """Salida 3: Notificación Push en Aplicación Móvil."""

    def __init__(self, nombre_app: str):
        self.nombre_app = nombre_app

    def actualizador(self, noticia: Noticia) -> None:
        print(f"  [APP MÓVIL - {self.nombre_app}] Notificación Push: "
              f"¡Última hora en {noticia.categoria}! {noticia.titular}")


# 6. SIMULACIÓN POR CONSOLA (Entrada y salida por pantalla)
def ejecutar_simulacion():
    # Instanciamos el Sujeto central
    agencia = Noticiero("Central Informativa")

    # Instanciamos los 4 reporteros exigidos en el enunciado
    reporteros = [
        Reportero("Carlos Piedra", "Política"),
        Reportero("Laura Esperanza", "Tecnología"),
        Reportero("Diego Herrera", "Deportes"),
        Reportero("Sofía Jacanamijoy", "Economía"),
    ]

    # Instanciamos los 3 canales de salida (Observadores concretos)
    canal_tv = CanalTV("Noticias El Chuigüiro")
    pagina_web = PaginaWeb("www.diarioamarillo.com")
    app_movil = AppMovil("InfoAlert App")

    # Registramos inicialmente los 3 canales en la agencia
    agencia.agregar_observador(canal_tv)
    agencia.agregar_observador(pagina_web)
    agencia.agregar_observador(app_movil)

    while True:
        print("\n" + "=" * 60)
        print("SISTEMA DE DIFUSIÓN DE NOTICIAS")
        print("=" * 60)
        print("1. Enviar noticia (Seleccione entre los 4 reporteros)")
        print("2. Gestionar suscripciones de canales (Activar / Desactivar)")
        print("3. Ejecutar prueba automática con los 4 reporteros")
        print("4. Salir")
        opcion = input("Seleccione una opción (1-4): ").strip()

        if opcion == "1":
            print("\nReporteros disponibles:")
            for idx, rep in enumerate(reporteros, start=1):
                print(f"  {idx}. {rep.nombre} - Sección: {rep.especialidad}")

            try:
                sel = int(input("Elija el número del reportero (1-4): ")) - 1
                if 0 <= sel < len(reporteros):
                    titular = input("Ingrese el titular de la noticia: ").strip()
                    contenido = input("Ingrese el resumen de la noticia: ").strip()
                    reporteros[sel].enviar_noticia(agencia, titular, contenido)
                else:
                    print("[⚠ERROR⚠] Número de reportero inválido.")
            except ValueError:
                print("[⚠ERROR⚠] Debe ingresar un número válido.")

        elif opcion == "2":
            print("\nGestión de canales:")
            print("  1. Suscribir Canal TV        |    4. Desuscribir Canal TV")
            print("  2. Suscribir Página Web      |    5. Desuscribir Página Web")
            print("  3. Suscribir App Móvil       |    6. Desuscribir App Móvil")
            sub_op = input("Elija una acción (1-6): ").strip()

            acciones = {
                "1": (agencia.agregar_observador, canal_tv),
                "2": (agencia.agregar_observador, pagina_web),
                "3": (agencia.agregar_observador, app_movil),
                "4": (agencia.eliminar_observador, canal_tv),
                "5": (agencia.eliminar_observador, pagina_web),
                "6": (agencia.eliminar_observador, app_movil),
            }
            if sub_op in acciones:
                metodo, canal = acciones[sub_op]
                metodo(canal)
            else:
                print("[ERROR⚠] Opción no válida.")

        elif opcion == "3":
            # Demostración secuencial con los 4 reporteros
            reporteros[0].enviar_noticia(
                agencia,
                "Se aprueba nueva reforma de transparencia",
                "El congreso votó a favor de la ley para la transparencia en contratistas."
            )
            reporteros[1].enviar_noticia(
                agencia,
                "Lanzan nuevo estándar de arquitectura modular",
                "Facilita la reutilización de componentes en sistemas distribuidos."
            )
            # Desuscribimos la TV para evidenciar el desacoplamiento dinámico
            print("\n--- Desconectando Canal TV por mantenimiento ---")
            agencia.eliminar_observador(canal_tv)

            reporteros[2].enviar_noticia(
                agencia,
                "Final definida en el campeonato nacional de Tapitas",
                "El partido de ida se jugará este domingo a las 18:00."
            )
            reporteros[3].enviar_noticia(
                agencia,
                "Crecimiento del sector tecnológico supera proyecciones",
                "La inversión en software creció un 14% este trimestre."
            )

        elif opcion == "4":
            print("Cerrando simulación del sistema de noticias...(Shut down)")
            break
        else:
            print("[⚠ERROR⚠] Opción inválida, intente nuevamente.")


if __name__ == "__main__":
    ejecutar_simulacion()