# Changelog - Awtrix NG / Awtrix 3 Plugin

> **IMPORTANT**
>
> If there is no specific information about an update, it is solely due to documentation, translation, or minor text improvements.

## Version 0.9.2 (2026-12-25) - Beta Release

- **Jeedom 4.4+ Compatibility**: migrated alerts, dialogs, and dashboard widget updates to `jeeDialog`, `setJeeValues`, and `jeedom.cmd.addUpdateFunction`, plus PHP 8.2+ compatibility.
- **Debian 13 (Trixie) Support**: raised `os.max` to `13.99` in `info.json`.
- **Offline Clock Logging**: when *Silence errors in Message Center* is enabled, offline HTTP connection failures are logged as `warning` instead of `error`.
- **Security Hardening**: restricted preset command deletion to `awtrixng` commands, `.htaccess` protection for backups, and host/port validation.

## Version 0.9.1 (2026-11-29) - Beta Release

- **Reorganized Top Toolbar**: grouped secondary utilities under a **Tools** dropdown so tabs always stay on a single clean row.
- **Dark & Light Theme Readability**: fixed background and contrast issues in the *Equipment, IP & Size* tab, detected hardware box, multi-panel section, and help texts.
- **Cleaner *Equipment, IP & Size* Tab**: made secondary sections (*Multi-Panel Copy* and *Command Tester*) collapsible by default.
- ***Panel Information (Carousel)* Tab**: added on-screen explanation covering automatic *cron* updates, auto-removal when disabled, and how it differs from scenarios.
- **Live Tester & Scenario Assistant**: sticky LED matrix preview while scrolling and new **Import from Tester** button to copy text, icon, and color in one click.
- **Jeedom Guidelines Compliance**: removed unnecessary closing PHP tags and duplicate icon file.

## Version 0.9.0 (2026-11-15) - Beta Release

- **Full AWTRIX NG & AWTRIX 3 / Legacy Compatibility**: automatic firmware and matrix detection, smart audio routing (`/api/sound` for MP3 and `/api/rtttl` for RTTTL on AWTRIX 3), live screen capture (`/api/v1/display/screen` and `/api/screen`), and clear notice for `tts` (AWTRIX NG only).
- **Custom Dashboard Widget** (dark chassis + amber LED accent): direct link to panel, online status, firmware/resolution badge, available telemetry, current app, quick controls (previous app, display power toggle, dismiss notification, next app), brightness slider, and universal command selector with sound dropdown.
- **Per-Panel Interactive Command Tester & Live Visualizer**: tailored to each panel's firmware and exact pixel resolution (`32×8`, `52×16`, `DIY`), featuring smooth non-overlapping live refresh and dropdowns for available sounds, installed icons, and colors.
- **Streamlined Model Selector**: shows only the active panel model with a **Change model** toggle button.
- **Maintenance Mode & Disclaimer**: global command reload, firmware re-detection, and carousel sync across all panels from plugin configuration.
- **Complete trilingual translations & manuals** in Spanish, French, and English.
