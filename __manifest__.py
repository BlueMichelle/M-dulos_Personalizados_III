# -*- coding: utf-8 -*-
{
    'name': "Módulo de Ejemplo",
    'summary': "Ejemplo mínimo para crear un modelo y aparecer en Apps",
    'description': """
Módulo de ejemplo creado con scaffold. Contiene un modelo simple llamado
`modelo_de_ejemplo` con un campo `name`.
    """,
    'author': "Michelle",
    'website': "",
    # Categoría para agrupar los grupos de seguridad (crea base.module_category_human_resources_employees)
    'category': 'Human Resources/Employees',
    'version': '18.0.1.0.0',
    'depends': ['base'],
'data': [
        'data/groups.xml',
        'security/ir.model.access.csv',
        'views/ejemplo_views.xml',
    ],
    'demo': [],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}

