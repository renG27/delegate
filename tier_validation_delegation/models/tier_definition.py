from odoo import fields, models

class TierDefinition(models.Model):
    _inherit = 'tier.definition'

    delegate_id = fields.Many2one(
        'res.users', 
        string='Delegate Approver',
        help='If the primary reviewer is unavailable, this user can also approve the document.'
    )
