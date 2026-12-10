<div align="center">

# 🎨 Nord Recharged

### Temas inspirados en Nord para IntelliJ IDEA

[English](README.md) | **Español**

![Nord Recharged](docs/marketplace/banner.png)

</div>

---

## Siete temas

| Tema | Variante | Ideal para |
|---|---|---|
| **Nord Recharged Dark** | Oscuro | Amantes del Nord clásico y minimalista |
| **Nord Recharged Light** | Claro | Entornos luminosos y trabajo diurno |
| **Nord Recharged OLED** | Oscuro (OLED) | Pantallas OLED y salas oscuras |
| **Nordic Recharged Dark** | Oscuro | Usuarios de Nordic Neovim |
| **Nordic Recharged Light** | Claro | Nordic Neovim en entornos claros |
| **OneNord Dark Recharged** | Oscuro | Usuarios de One Dark con paleta Nord |
| **OneNord Light Recharged** | Claro | Usuarios de One Light con paleta Nord |

## Características

- Paletas Nord, Nordic y OneNord con variantes dark/light, más la variante OLED dark-only.
- **649 atributos de editor por tema**, con cobertura completa de Markdown, SQL, JSON y YAML.
- Atributos específicos para Java, Kotlin, Python, JavaScript/TypeScript, Go, Rust, PHP, Ruby, C/C++, XML/HTML y más.
- **631 rutas UI aplanadas** en los siete temas: recent projects, notificaciones, tooltips, badges, AI/help, VCS, editor, tabs y status bar.
- **27 claves de iconos** idénticas en los siete temas.
- Accesibilidad: el texto no decorativo mantiene al menos 3:1 de contraste y la UI también se valida.
- Contraste validado automáticamente y reporte en `build/reports/theme-contrast.md`.
- Compatibilidad verificada con IntelliJ IDEA 2023.3, 2024.3, 2025.3 y 2026.3.
- Capturas de los siete temas y galería de Markdown, JSON, YAML, terminal, búsqueda y diff.

## Novedades en 2.0.1

- **Pulido de Nord OLED**: scrollbars visibles, hover coherente en Git log y marcadores de cobertura a ≥3:1 sobre negro puro.
- **Contraste**: los fondos de file colors llegan a 4.5:1 con el texto del tema (verde de Nord/OLED, amarillo de Nordic dark y OneNord dark).
- **Contrato UI más limpio**: seis rutas UI duplicadas eliminadas (siete entradas aplanadas); 631 rutas UI aplanadas y 27 iconos en los siete temas.
- **Validación reforzada**: el validador rechaza claves UI duplicadas y comprueba los seis file colors; 476 pares UI.
- **Sin cambios incompatibles**: se mantienen los siete temas, la compatibilidad 2023.3–2026.3 y el stack Gradle 9.9.3 + IntelliJ Platform Gradle Plugin 2.20.1.

## Instalación

1. Abre **Settings → Plugins → Marketplace**.
2. Busca **Nord Recharged**.
3. Instala y reinicia IntelliJ IDEA.
4. Ve a **Settings → Appearance & Behavior → Appearance → Theme** y elige un tema.
5. En **Editor → Color Scheme**, selecciona el esquema del mismo nombre.

> **Nota:** desde 1.8.0 los nombres de los esquemas coinciden con los nombres de los temas. Si el esquema se reinicia al actualizar, vuelve a seleccionarlo.

## Capturas

Las capturas de los siete temas están en [`docs/`](docs/) y la galería de funcionalidades en [`docs/gallery/`](docs/gallery/). La variante OLED tiene además su propia captura de QA en [`docs/oled/qa/editor.png`](docs/oled/qa/editor.png).

## Validación

```bash
python3 scripts/validate_themes.py
./gradlew clean build verifyPlugin
```

## Publicación

Consulta [`PUBLISHING.md`](PUBLISHING.md) para firmar y publicar en JetBrains Marketplace.

## Créditos

- **Nord:** Arctic Ice Studio & Sven Greb
- **OneNord:** Ryan Mehri
- **Nordic:** AlexvZyl
- **One Dark:** Atom Editor

## Licencia

MIT. Consulta [`LICENSE`](LICENSE).
