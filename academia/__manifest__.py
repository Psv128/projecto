{
    'name': 'Academia',
    'version': '16.0.1.0.0',
    'summary': 'Gestión de cursos y alumnos',
    'category': 'Education',
    'author': 'Copiloto',
    'license': 'LGPL-3',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/academy_menu.xml',
        'views/course_views.xml',
        'views/student_views.xml',
    ],
    'installable': True,
    'application': True,
}
