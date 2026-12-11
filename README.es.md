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

## Novedades en 2.1.0

- **Pase de contraste en los seis temas**: los bordes de Nord Light y 58 claves dependientes vuelven a ser visibles; los enlaces llegan a 4.5:1; los textos de debugger/live template/merge de Nord Light y del ComboBox/debugger de OneNord Dark quedan legibles.
- **Scrollbars en todos los temas**: thumbs ≥2.35:1 y hover ≥3.31:1 en los siete.
- **Cobertura y code fences**: marcadores de cobertura y Markdown code fences a ≥3:1 en todos los temas.
- **Selección inactiva visible**: Nord, Nordic y OLED mantienen la selección inactiva distinguible.
- **Validación reforzada**: 672 pares UI, más comprobaciones de selección, bordes, scrollbars, cobertura y code fences.
- **Sin cambios incompatibles**: 649 atributos de editor, 631 rutas UI aplanadas, 27 iconos y compatibilidad 2023.3–2026.3.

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
