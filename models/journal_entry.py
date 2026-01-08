from odoo import models, fields, api
from odoo.exceptions import AccessError


class JournalEntry(models.Model):
    _name = 'journal.entry'
    _description = 'Запис журналу спеціаліста'
    _order = 'date desc, id desc'

    partner_id = fields.Many2one(
        'res.partner',
        string='Клієнт',
        required=True,
        ondelete='cascade',
        index=True,
        help='Клієнт, для якого створено запис'
    )
    date = fields.Datetime(
        string='Дата',
        required=True,
        default=lambda self: fields.Datetime.now(),
        index=True,
        help='Дата та час створення запису'
    )
    specialist_id = fields.Many2one(
        'res.users',
        string='Спеціаліст',
        required=True,
        default=lambda self: self.env.user,
        index=True,
        help='Спеціаліст, який створив запис'
    )
    content = fields.Html(
        string='Зміст запису',
        required=True,
        help='Текст запису журналу'
    )

    @api.model
    def create(self, vals):
        """Автоматичне встановлення спеціаліста при створенні"""
        if 'specialist_id' not in vals:
            vals['specialist_id'] = self.env.user.id
        return super(JournalEntry, self).create(vals)

    def write(self, vals):
        """Перевірка прав при редагуванні - тільки власник може редагувати"""
        for record in self:
            if not record.specialist_id == self.env.user and \
               not self.env.user.has_group('journal_of_specialist.group_journal_admin'):
                raise AccessError("Ви можете редагувати тільки свої записи")
        return super(JournalEntry, self).write(vals)

    def unlink(self):
        """Перевірка прав при видаленні"""
        for record in self:
            if not record.specialist_id == self.env.user and \
               not self.env.user.has_group('journal_of_specialist.group_journal_admin'):
                raise AccessError("Ви можете видаляти тільки свої записи")
        return super(JournalEntry, self).unlink()
