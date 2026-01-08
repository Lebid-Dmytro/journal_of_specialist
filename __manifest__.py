{
    'name': 'Журнал спеціаліста',
    'version': '1.0.0',
    'category': 'Customer Relationship Management',
    'summary': 'Журнал записів спеціаліста по клієнтах',
    'description': """
Модуль дозволяє:
- створювати записи журналу для клієнтів
- переглядати історію записів у картці клієнта
- керувати правами доступу (спеціаліст / адміністратор)
    """,
    'author': 'Dmytro Lebid',
    'depends': ['base', 'contacts'],
    'data': [
        'security/ir.model.access.csv',
        'security/journal_security.xml',
        'views/journal_entry_views.xml',
        'views/res_partner_views.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
