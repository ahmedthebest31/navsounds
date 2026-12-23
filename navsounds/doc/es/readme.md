# navSounds

navSounds es un complemento de NVDA que reproduce un sonido al desplazarse y al escribir: uno distinto para cada tipo de elemento en el que se detiene, y un sonido de teclado para cada tecla. Los dos se pueden cambiar.

## Acerca del complemento

La idea viene del complemento abandonado "objsounds" de Tyler Spivey. Llevaba mucho tiempo sin actualizarse, así que este complemento continúa la idea y se mantiene al día con NVDA.

Creado por Ahmed Samy (AhmedTheBest), ahmedthebest31@gmail.com, con aportes de mesteranas.

- [GitHub](https://github.com/ahmedthebest31/navsounds)
- [Donaciones](https://www.paypal.me/ahmedthebest31)

## Características

- Un sonido para el rol y el estado del elemento en el que se detiene: botones, enlaces, encabezados, casillas de verificación, elementos de lista y otros.
- Sonidos de teclado al escribir, con el paquete que se elija.
- Una página de configuración para los paquetes, el volumen y las demás opciones.
- Los paquetes propios se importan desde un archivo .zip.
- Hay más paquetes para descargar en la tienda de sonidos.
- Funciona desde NVDA 2019.3, en Windows.

## El atajo

NVDA+alt+n activa y desactiva los sonidos de objetos. Pulsarlo dos veces cambia los sonidos de teclado y deja los de objetos como estaban.

Se puede asignar otra tecla en el menú NVDA, Preferencias, Gestos de entrada, sonidos de navegación.

## Configuración

En el menú NVDA, Preferencias, Configuración, sonidos de navegación.

- El paquete de sonidos para elementos y el de escritura, cada uno con un botón para escucharlo.
- El volumen.
- Si el rol y el estado del elemento se dicen junto con el sonido.
- Los sonidos al pasar el ratón, y cuánto esperar antes de reproducirlos.
- Si los sonidos de navegación suenan también al moverse con las flechas.
- Si los sonidos de teclado se limitan a los campos de texto.
- Botones para abrir la tienda, importar un paquete desde un .zip y abrir la carpeta de paquetes importados o la de los sonidos incluidos.

## Paquetes de sonidos

Un paquete es una carpeta de archivos wav: un sonido por tipo de elemento, o un juego de sonidos de teclado. El complemento trae varios.

- Para conseguir más, abre la [tienda de sonidos](https://ahmedthebest31.github.io/navsounds/store/) y descarga uno, o pulsa el botón de la tienda en la configuración.
- Para instalarlo, pulsa "importar tema de sonidos..." en la configuración, elige el .zip descargado, indica qué tipo de sonidos contiene, y luego selecciona el paquete nuevo en la lista y guarda.
- El paquete importado queda en la carpeta de configuración de NVDA, así que sigue ahí cuando se actualiza el complemento.

## Instalación

Si NVDA está instalado en el equipo:

1. Descarga la última versión desde la página de [versiones](https://github.com/ahmedthebest31/navsounds/releases/).
2. Abre el archivo descargado y confirma la instalación.
3. NVDA se reinicia solo y navSounds queda listo.

Si usas una copia portable de NVDA:

1. Descarga la última versión desde la página de [versiones](https://github.com/ahmedthebest31/navsounds/releases/).
2. Abre NVDA.
3. En el menú NVDA, Herramientas, Administrar complementos.
4. Pulsa Instalar y elige el archivo descargado.
5. Reinicia NVDA.

Para saber qué trae una versión nueva, mira la página de versiones en GitHub o la sección "Novedades" del cuadro de actualización que muestra NVDA cuando hay una actualización de complementos disponible.

## Contribuir

Los errores, las ideas y las solicitudes de cambio son bienvenidos en [GitHub](https://github.com/ahmedthebest31/navsounds). Gracias en especial a [mesteranas](https://github.com/mesteranas/) por su trabajo en este complemento.
