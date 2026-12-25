# Registro de Cambios (Changelog) - Plugin Awtrix NG / Awtrix 3

> **IMPORTANTE**
>
> Si no hay información específica sobre una actualización, se debe únicamente a mejoras de documentación, traducciones o textos menores.

## Versión 0.9.2 (25/12/2026) - Versión Beta

- **Compatibilidad Jeedom 4.4+**: migración de alertas, modales y widgets a `jeeDialog`, `setJeeValues` y `jeedom.cmd.addUpdateFunction`, además de compatibilidad con PHP 8.2+.
- **Soporte Debian 13 (Trixie)**: ampliado `os.max` a `13.99` en `info.json`.
- **Logs cuando el reloj está apagado**: si está activada la opción *Silenciar errores en Centro de Mensajes*, los fallos de conexión HTTP offline se registran como `warning` en lugar de `error`.
- **Seguridad**: validación de pertenencia al plugin `awtrixng` al eliminar comandos preconfigurados, protección `.htaccess` en backups y validación de host/puerto.

## Versión 0.9.1 (29/11/2026) - Versión Beta

- **Barra superior reorganizada**: menú desplegable **Herramientas** para utilidades secundarias, manteniendo las pestañas siempre alineadas en una sola fila.
- **Legibilidad en tema oscuro y claro**: corregidos fondos y contrastes en la pestaña *Equipo, IP y Tamaño*, cuadros de hardware detectado, gestión multi-panel y textos de ayuda.
- **Pestaña *Equipo, IP y Tamaño* más limpia**: secciones avanzadas (*Gestión Multi-Panel* y *Prueba de comandos*) colapsables por defecto.
- **Pestaña *Información del Panel (Carrusel)***: añadida explicación en pantalla sobre actualización automática por *cron*, borrado al desactivar y uso frente a escenarios.
- **Probador en Vivo y Asistente de Escenarios**: simulador LED fijo (*sticky*) al hacer scroll y botón **Importar del Probador** para copiar texto, icono y color al asistente en un clic.
- **Cumplimiento normativa Jeedom**: limpieza de etiquetas PHP finales e icono duplicado.

## Versión 0.9.0 (15/11/2026) - Versión Beta

- **Compatibilidad completa con AWTRIX NG y AWTRIX 3 / Legacy**: detección automática de firmware y matriz, enrutado inteligente de sonidos (`/api/sound` para MP3 y `/api/rtttl` para RTTTL en AWTRIX 3), lectura de pantalla en vivo (`/api/v1/display/screen` y `/api/screen`) y aviso claro para `tts` (exclusivo de AWTRIX NG).
- **Widget personalizado en el Dashboard** (tema oscuro + acento ámbar LED): enlace directo al panel, estado, insignia de firmware y resolución, telemetría disponible, app actual, controles rápidos (app anterior, encendido/apagado, descartar notificación, siguiente app), brillo y selector de todos los comandos con desplegable de sonidos.
- **Probador interactivo de comandos y Visualizador en vivo en cada panel**: adaptado al firmware y resolución exacta del dispositivo (`32×8`, `52×16`, `DIY`), con refresco fluido sin solapamientos y desplegables de sonidos disponibles, iconos instalados y colores.
- **Selector de modelo simplificado**: muestra únicamente el modelo correspondiente al panel con botón **Cambiar modelo**.
- **Modo Mantenimiento y Exención de Responsabilidad**: recarga global de comandos, re-detección de firmware y sincronización de carrusel en todos los paneles desde la configuración del plugin.
- **Traducciones y manuales completos** en español, francés e inglés.
