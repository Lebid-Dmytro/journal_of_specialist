from odoo import models, fields, api


class ResPartner(models.Model):
    _inherit = 'res.partner'

    journal_entry_ids = fields.One2many(
        'journal.entry',
        'partner_id',
        string='Записи журналу',
        help='Історія записів журналу для цього клієнта'
    )
    journal_entry_count = fields.Integer(
        string='Кількість записів',
        compute='_compute_journal_entry_count',
        help='Загальна кількість записів журналу'
    )

    @api.depends('journal_entry_ids')
    def _compute_journal_entry_count(self):
        """Підрахунок кількості записів журналу"""
        for partner in self:
            partner.journal_entry_count = len(partner.journal_entry_ids)

    def action_create_journal_entry_from_partner(self):
        """Відкриття wizard для створення запису журналу"""
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Створити запис журналу',
            'res_model': 'journal.entry.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {
                'default_partner_id': self.id,
            }
        }
