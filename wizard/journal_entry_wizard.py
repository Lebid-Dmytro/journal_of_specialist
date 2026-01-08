from odoo import models, fields, api
from odoo.exceptions import UserError


class JournalEntryWizard(models.TransientModel):
    _name = 'journal.entry.wizard'
    _description = 'Wizard створення запису журналу'

    partner_id = fields.Many2one(
        'res.partner',
        string='Клієнт',
        required=True,
        default=lambda self: self._default_partner_id(),
        help='Клієнт, для якого створюється запис'
    )
    template_ids = fields.Many2many(
        'journal.template',
        string='Шаблони',
        domain="[('active', '=', True)]",
        help='Виберіть один або кілька шаблонів для вставки'
    )
    content = fields.Html(
        string='Зміст запису',
        required=False,
        help='Текст запису. Ви можете відредагувати текст після вставки шаблонів'
    )

    @api.model
    def _default_partner_id(self):
        """Отримання ID партнера з контексту"""
        return self.env.context.get('default_partner_id') or self.env.context.get('active_id')

    @api.onchange('template_ids')
    def _onchange_templates(self):
        """Автоматична вставка шаблонів при виборі"""
        if not self.template_ids:
            return
        
        template_contents = [t.content for t in self.template_ids if t.active]
        if template_contents:
            new_content = '<br/>'.join(template_contents)
            if self.content:
                self.content = self.content + '<br/><br/>' + new_content
            else:
                self.content = new_content

    def action_create_entry(self):
        """Створення запису журналу"""
        self.ensure_one()
        
        if not self.content or not self.content.strip():
            raise UserError("Поле 'Зміст запису' не може бути порожнім")
        
        entry = self.env['journal.entry'].create({
            'partner_id': self.partner_id.id,
            'content': self.content or '',
            'date': fields.Datetime.now(),
            'specialist_id': self.env.user.id,
        })
        
        return {
            'type': 'ir.actions.act_window',
            'name': 'Запис журналу',
            'res_model': 'journal.entry',
            'res_id': entry.id,
            'view_mode': 'form',
            'target': 'current',
        }
