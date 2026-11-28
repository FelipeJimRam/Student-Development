=====================================================================
 LABORATORIO: PATRONES DE COMPORTAMIENTO  -  SISTEMA DE NOTICIAS
 Asignatura: Reutilizacion de Software (UNIR)
 Alumnos:    Andres Felipe Jimenez Ramirez
             Andres Alberto Suarez Munoz
 Patron:     Observer (Python)
=====================================================================

1. QUE CONTIENE ESTE PROYECTO
---------------------------------------------------------------------
Sistema de difusion de noticias multicanal implementado en Python
mediante el patron de comportamiento Observer. Cuatro reporteros
especializados envian noticias a una agencia central (Noticiero), la
cual notifica automaticamente y de forma desacoplada a tres canales
suscritos: Television, Pagina Web y Aplicacion Movil.

Estructura del repositorio:

  Archivo / Carpeta         Contenido
  ------------------------  -----------------------------------------
  sistema_noticias.py       Codigo fuente completo con las clases del
                            patron Observer y el menu interactivo.
  diagramas/                Diagrama UML de clases en formato PNG y
                            archivo fuente editable (.drawio / .png).
  README.txt                Guía de ejecución, estructura y pruebas.

El proyecto utiliza únicamente módulos de la biblioteca estándar de
Python (abc y datetime), por lo que no requiere instalar paquetes
externos ni archivos de configuración adicionales.


2. REQUISITOS Y COMO EJECUTARLO
---------------------------------------------------------------------
Requisito previo:
 - Python 3.10 o superior (por el uso de anotaciones de tipo modernas
   como Noticia | None).

Opción A - Desde la consola / terminal (Windows, Linux o macOS):
 1) Clonar el repositorio o descomprimir la carpeta del proyecto.
 2) Abrir una terminal dentro de la carpeta raíz del proyecto.
 3) Ejecutar el script principal:

    Windows (CMD / PowerShell):
      python "Patrones de Comportamiento en Noticiero.py"

    Linux / macOS:
      python3 "Patrones de Comportamiento en Noticiero.py"

Opción B - Desde un IDE (VS Code, PyCharm o IDLE):
 1) Abrir la carpeta del proyecto en el editor.
 2) Abrir el archivo "sistema_noticias.py".
 3) Ejecutar con el botón Run (en VS Code: Ctrl+F5 / Play).


3. OPCIONES DEL MENU INTERACTIVO
---------------------------------------------------------------------
Al iniciar el programa, se suscriben por defecto los tres canales
(CanalTV, PaginaWeb y AppMovil) a la agencia "Central Informativa" y
se despliega el siguiente menu por consola:

  Opción 1 - Enviar noticia (manual):
    Permite elegir uno de los 4 reporteros disponibles e ingresar por
    teclado el titular y el resumen de la noticia.

  Opción 2 - Gestionar suscripciones de canales:
    Permite activar (agregar_observador) o desactivar en caliente
    (eliminar_observador) cada canal de salida (TV, Web o App) en
    tiempo de ejecucion.

  Opción 3 - Ejecutar prueba automatica con los 4 reporteros:
    Simula un flujo completo: publican los dos primeros reporteros con
    los 3 canales activos, luego se desconecta CanalTV por
    mantenimiento y publican los dos reporteros restantes.

  Opción 4 - Salir:
    Finaliza de manera controlada la ejecución del simulador.


4. SALIDA ESPERADA (PRUEBA AUTOMATICA - OPCION 3)
---------------------------------------------------------------------
Al seleccionar la opción 3 en el menu, la consola muestra la difusión
inicial hacia los 3 canales y posteriormente la baja dinámica de
CanalTV sin afectar a PaginaWeb ni a AppMovil:

    [SISTEMA] Suscriptor agregado!: CanalTV
    [SISTEMA] Suscriptor agregado!: PaginaWeb
    [SISTEMA] Suscriptor agregado!: AppMovil

    Seleccione una opcion (1-4): 3

    >>> [Central Informativa] Nueva noticia recibida de Carlos Piedra (17:45:12) <<<
      [TV - Noticias El Chuiguiro] CINTILLO EN VIVO (POLITICA): 'Se aprueba nueva reforma de transparencia' | Informa: Carlos Piedra
      [WEB - www.diarioamarillo.com] Articulo publicado [17:45:12]: 'Se aprueba nueva reforma de transparencia' -> El congreso voto a favor de la ley para la transparencia en contratistas.
      [APP MOVIL - InfoAlert App] Notificación Push: ¡Ultima hora en Política! Se aprueba nueva reforma de transparencia

    >>> [Central Informativa] Nueva noticia recibida de Laura Esperanza (17:45:12) <<<
      [TV - Noticias El Chuiguiro] CINTILLO EN VIVO (TECNOLOGIA): 'Lanzan nuevo estándar de arquitectura modular' | Informa: Laura Esperanza
      [WEB - www.diarioamarillo.com] Articulo publicado [17:45:12]: 'Lanzan nuevo estándar de arquitectura modular' -> Facilita la reutilizacion de componentes en sistemas distribuidos.
      [APP MOVIL - InfoAlert App] Notificacion Push: ¡Ultima hora en Tecnología! Lanzan nuevo estándar de arquitectura modular

    --- Desconectando Canal TV por mantenimiento ---
    [SISTEMA] Suscriptor eliminado!: CanalTV

    >>> [Central Informativa] Nueva noticia recibida de Diego Herrera (17:45:12) <<<
      [WEB - www.diarioamarillo.com] Articulo publicado [17:45:12]: 'Final definida en el campeonato nacional de Tapitas' -> El partido de ida se jugara este domingo a las 18:00.
      [APP MOVIL - InfoAlert App] Notificación Push: ¡Ultima hora en Deportes! Final definida en el campeonato nacional de Tapitas

    >>> [Central Informativa] Nueva noticia recibida de Sofia Jacanamijoy (17:45:12) <<<
      [WEB - www.diarioamarillo.com] Articulo publicado [17:45:12]: 'Crecimiento del sector tecnológico supera proyecciones' -> La inversion en software creció un 14% este trimestre.
      [APP MOVIL - InfoAlert App] Notificacion Push: ¡Ultima hora en Economia! Crecimiento del sector tecnológico supera proyecciones


5. ESTRUCTURA DEL CODIGO Y ROLES DEL PATRON
---------------------------------------------------------------------
Roles del patron Observer en sistema_noticias.py:

  Sujeto (abstracta) .... Sujeto(ABC): define el contrato para
                          agregar_observador(), eliminar_observador()
                          y notificar_observadores().
  Sujeto concreto ....... Noticiero(Sujeto): mantiene la lista
                          privada _observadores y _ultima_noticia;
                          al recibir una noticia mediante
                          publicar_noticia(), dispara la difusion.
  Observador (abstracta)  Observador(ABC): define la interfaz comun
                          actualizador(noticia: Noticia) -> None.
  Observadores concretos  CanalTV, PaginaWeb y AppMovil: implementan
                          actualizador() adaptando la noticia a su
                          propio formato de salida.

Clases de dominio y simulación:
  Noticia ............... Encapsula titular, contenido, reportero,
                          categoria y hora exacta de publicacion.
  Reportero ............. Representa a los 4 periodistas (Carlos
                          Piedra, Laura Esperanza, Diego Herrera y
                          Sofia Jacanamijoy); construye la Noticia y
                          la envía al Noticiero con enviar_noticia().
  ejecutar_simulacion() . Función principal con el menu interactivo.

El análisis teórico, la comparativa con otros patrones, el diagrama
UML y las conclusiones se encuentran en el informe entregado
(Laboratorio Patrones de comportamiento AFJR - AASM.pdf).


6. COMO EXTENDER EL SISTEMA (PRINCIPIO ABIERTO/CERRADO)
---------------------------------------------------------------------
Para incorporar un nuevo canal de difusion (por ejemplo, BoletinCorreo
o BotTelegram) sin modificar Noticiero ni Reportero:
 1) Crear una nueva clase que herede de Observador.
 2) Implementar el metodo actualizador(self, noticia: Noticia) -> None.
 3) Instanciar el canal en ejecutar_simulacion() y registrarlo con
    agencia.agregar_observador(nuevo_canal).
