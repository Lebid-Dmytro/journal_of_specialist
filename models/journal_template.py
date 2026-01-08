from odoo import models, fields


class JournalTemplate(models.Model):
    _name = 'journal.template'
    _description = 'Шаблон запису журналу'
    _order = 'name'

    name = fields.Char(
        string='Назва шаблону',
        required=True,
        help='Назва шаблону для ідентифікації'
    )
    content = fields.Text(
        string='Зміст шаблону',
        required=True,
        help='Текстовий контент шаблону'
    )
    active = fields.Boolean(
        string='Активний',
        default=True,
        help='Чи доступний шаблон для використання'
    )
