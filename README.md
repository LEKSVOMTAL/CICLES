# SyncCycle

Aplicación web progresiva (PWA) ligera y de privacidad local para el seguimiento de ciclos, estimación de ventanas y registro de bitácora individual por perfil.

## Características principales

* **Almacenamiento 100% local:** Todos los perfiles, fechas y apuntes se guardan en `localStorage` dentro del dispositivo, sin envío de datos a servidores externos.
* **Cálculo autónomo y proyección continua:** Proyecta ciclos hacia adelante a partir de las fechas registradas (incluso si hay meses sin registro intermedio) y muestra ventanas probables junto con los próximos ciclos estimados.
* **Confianza progresiva (`%`):** Ajusta el porcentaje de confianza según la cantidad de fechas registradas, la regularidad de los intervalos y las señales o notas fechadas.
* **Bitácora individual por perfil:** Permite registrar apuntes categorizados (*Antojo*, *Señal / Pico*, *Plan*, *Evitar*, *Dato*), editarlos, filtrarlos y destacar una nota clave en las alertas.
* **Privacidad y control:** Incluye modo discreto (desenfoque de datos sensibles), bloqueo opcional con PIN de 4 dígitos y exportación/importación manual de respaldos en formato `.json`.
* **Soporte offline:** Configurado con `manifest.json` y `service-worker.js` para funcionar sin conexión tras la carga inicial.

## Archivos del repositorio

* `index.html` — Interfaz completa, motor de cálculo y gestión de datos locales.
* `manifest.json` — Configuración de la PWA e íconos para instalación y empaquetado.
* `service-worker.js` — Caché local y funcionamiento sin conexión.
* `privacy.html` — Política de privacidad de la aplicación.
* `icon.png` — Ícono principal de la aplicación.

## Privacidad y respaldo

Los datos se almacenan exclusivamente en el navegador o contenedor de la aplicación en el dispositivo. Se recomienda usar periódicamente el botón de respaldo (`💾`) para descargar una copia `.json` antes de cambiar de equipo o limpiar datos del navegador.
