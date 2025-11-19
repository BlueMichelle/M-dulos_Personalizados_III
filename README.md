# Tarea 9 – Módulos Personalizados III (Vistas, Acciones y Menús)

Este módulo ejemplifica la creación de vistas, acciones y menús en Odoo para el modelo `modelo_de_ejemplo`.

## 1) Acción (ir.actions.act_window)

La acción abre una ventana sobre el modelo y define los modos de vista `list,form`.

- Record: `action_modelo_de_ejemplo`
- Modelo destino: `modelo_de_ejemplo`
- Vistas admitidas: lista y formulario

## 2) Menús (ir.ui.menu)

Se declara:
- Menú raíz: `Ejemplos`
- Menú de nivel 2: `Registros` (con la acción asociada)

Estructura: nivel 0 (root) → nivel 2 (acción obligatoria).

## 3) Vista de Lista (Tree/List View)

- ID de la vista: `view_modelo_de_ejemplo_tree`
- Atributos: `string="Registros de Ejemplo"`, `editable="bottom"` para edición inline al final.
- Campos: `name`

## 4) Vista de Formulario

- ID de la vista: `view_modelo_de_ejemplo_form`
- Estructura:
  - `form` con `sheet` para diseño responsive
  - Encabezado `oe_title` con `label` + `field`
  - `separator` y `group` para organizar el contenido

## Archivos relevantes

- Modelo: `models/ejemplo.py`
- Vistas, acción y menús: `views/ejemplo_views.xml`
- Seguridad:
  - Grupos: `data/groups.xml`
  - ACLs: `security/ir.model.access.csv`
- Manifiesto: `__manifest__.py`

## Cómo probar en Odoo

1. Arranca/actualiza servicios (Docker):
   - `docker-compose up -d`
   - Si ya estaban levantados, `docker-compose restart odoo`
2. En Odoo (http://localhost:8069):
   - Apps → Update Apps List
   - Busca "Módulo de Ejemplo" e instala/actualiza
3. Navega al menú: Ejemplos → Registros
   - Vista Lista: edita registros desde el final (editable="bottom")
   - Vista Formulario: observa el encabezado y la organización con `separator`/`group`

## Capturas y vídeo (entrega)

- Captura: desde Ejemplos → Registros, toma una captura de la vista lista y del formulario.
- Vídeo: graba un recorrido (crear un registro desde la lista, abrir en formulario, explicar estructura).
  - En Ubuntu puedes usar la grabación integrada o herramientas como OBS.

## Subida a GitHub

Opción A: Subir todo el proyecto (recomendado si es tu entorno de trabajo completo)

```bash
# desde la raíz del proyecto
git init
git add .
git commit -m "feat(mi_modulo): vistas, accion y menus (Tarea 9)"
# crea un repo en GitHub (usuario: BlueMichelle) y copia la URL SSH o HTTPS
git remote add origin git@github.com:BlueMichelle/odoo-docker-project.git
# o bien: https://github.com/BlueMichelle/odoo-docker-project.git
git push -u origin main
```

Opción B: Subir solo el módulo `addons/mi_modulo` a un repo independiente

```bash
cd addons/mi_modulo
git init
git add .
git commit -m "feat: vistas, accion y menus (Tarea 9)"
# crea un repo en GitHub, p.ej. mi_modulo
git remote add origin git@github.com:BlueMichelle/mi_modulo.git
# o HTTPS si prefieres
git push -u origin main
```

Asegúrate de crear el repositorio en GitHub antes y de tener las credenciales configuradas (SSH o token).