<div align="center">

# 🎨 Nord Recharged

### Temas inspirados en Nord para IntelliJ IDEA

[English](README.md) | **Español**

![Nord Recharged](docs/marketplace/banner.png)

</div>

---

## Seis temas

| Tema | Variante | Ideal para |
|---|---|---|
| **Nord Recharged Dark** | Oscuro | Amantes del Nord clásico y minimalista |
| **Nord Recharged Light** | Claro | Entornos luminosos y trabajo diurno |
| **Nordic Recharged Dark** | Oscuro | Usuarios de Nordic Neovim |
| **Nordic Recharged Light** | Claro | Nordic Neovim en entornos claros |
| **OneNord Dark Recharged** | Oscuro | Usuarios de One Dark con paleta Nord |
| **OneNord Light Recharged** | Claro | Usuarios de One Light con paleta Nord |

## Características

- Paletas Nord, Nordic y OneNord con variantes dark/light.
- **631 atributos de editor por tema**, con cobertura completa de Markdown, SQL, JSON y YAML.
- Atributos específicos para Java, Kotlin, Python, JavaScript/TypeScript, Go, Rust, PHP, Ruby, C/C++, XML/HTML y más.
- UI consistente en los seis temas: mismas 59 claves de primer nivel y 424 claves anidadas.
- Accesibilidad: el texto no decorativo mantiene al menos 3:1 de contraste.
- Contraste validado automáticamente y reporte en `build/reports/theme-contrast.md`.
- Compatibilidad verificada con IntelliJ IDEA 2023.3, 2024.3, 2025.3 y 2026.3.
- Capturas de los seis temas y galería de Markdown, JSON, YAML, terminal, búsqueda y diff.

## Instalación

1. Abre **Settings → Plugins → Marketplace**.
2. Busca **Nord Recharged**.
3. Instala y reinicia IntelliJ IDEA.
4. Ve a **Settings → Appearance & Behavior → Appearance → Theme** y elige un tema.
5. En **Editor → Color Scheme**, selecciona el esquema del mismo nombre.

> **Nota:** desde 1.8.0 los nombres de los esquemas coinciden con los nombres de los temas. Si el esquema se reinicia al actualizar, vuelve a seleccionarlo.

## Capturas

Las capturas de los seis temas están en [`docs/`](docs/) y la galería de funcionalidades en [`docs/gallery/`](docs/gallery/).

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
