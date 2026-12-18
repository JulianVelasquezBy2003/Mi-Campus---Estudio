# Mi campus de estudio

App web para organizar los estudios: clases, tareas, exámenes, PDF con anotaciones, pomodoro, horario, apuntes y herramientas de programación. Tiene tema oscuro, se instala en el celular y **funciona sin internet**. Todo se guarda en el propio dispositivo.

## Qué incluye

- **Estudio:** inicio con resumen del día, tablero por etapas, mis clases, exámenes con recordatorio, tareas (con gestos de deslizar), pomodoro, horario semanal, apuntes y resumen semanal.
- **PDF:** lector con modo oscuro para hojas blancas, lápiz, marcador, texto, borrador, girar y separar páginas, y descarga del PDF editado.
- **Herramientas:** graficador de funciones.
- **Programación:** editor de código en vivo (HTML, CSS y JavaScript), práctica de SQL, fragmentos de código y diario de errores con búsqueda.
- **Instalable y sin conexión:** se guarda en el celular y abre sin internet. Puede avisar de exámenes y entregas.

## Dónde se guardan los datos

En el navegador del dispositivo (los PDF en IndexedDB). No hay servidor ni cuenta. Si se borran los datos del navegador o se desinstala la app, se pierde todo, y el celular y la computadora no se sincronizan.

## Estructura

```
src/crm-estudio.html   Código de la app (un solo archivo)
src/sw.template.js     Plantilla del service worker (sin conexión y avisos)
build.py               Arma la app lista para publicar
package.json           Librerías que se guardan dentro de la app
firebase.json          Configuración para Firebase Hosting
public/                App ya armada (la que se publica)
```

## Armar la app

Necesitas Node.js y Python 3 con Pillow (`pip install pillow`).

```
npm install
python3 build.py          # crea la carpeta public
python3 build.py docs     # para GitHub Pages, crea la carpeta docs
```

El script copia las librerías y las letras dentro de la app, crea los íconos y el manifiesto, y genera el service worker. Así la app no pide nada a internet una vez instalada.

## Publicar

**Firebase Hosting**

```
npm install -g firebase-tools
firebase login
firebase init hosting     # carpeta pública: public, sin reescritura a index.html
firebase deploy --only hosting
```

**GitHub Pages**

1. Ejecuta `python3 build.py docs` y sube la carpeta `docs`.
2. En el repositorio: **Settings**, luego **Pages**.
3. En **Branch** elige `main` y la carpeta `/docs`, y pulsa **Save**.
4. Al cabo de un minuto la app queda en `https://TU-USUARIO.github.io/NOMBRE-DEL-REPOSITORIO/`.

## Instalar en el celular

1. Abre la dirección de la app **con internet**, una primera vez, para que se guarde todo.
2. **Android (Chrome):** menú de los tres puntos, luego **Instalar app**.
3. **iPhone (Safari):** botón Compartir, luego **Añadir a pantalla de inicio**.

## Cuando se publica una versión nueva

La app instalada la descarga sola la próxima vez que se abre con internet. Para forzarla, ciérrala por completo y ábrela de nuevo.

## Limitaciones

- El editor de PDF añade anotaciones, pero no cambia el texto que ya trae el PDF.
- Los avisos con la app cerrada dependen del sistema: funcionan en Android (Chrome) cuando lo permite y no están garantizados. En iPhone solo con la app instalada.
- No hay copia de seguridad automática: pendiente de agregar un botón para exportar e importar los datos.
