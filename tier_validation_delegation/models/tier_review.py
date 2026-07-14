from odoo import api, models

class TierReview(models.Model):
    _inherit = 'tier.review'

    @api.model_create_multi
    def create(self, vals_list):
        reviews = super(TierReview, self).create(vals_list)
        for review in reviews:
            if review.definition_id and review.definition_id.review_type == 'individual' and review.definition_id.delegate_id:
                # Masukkan delegate saat review baru lahir
                review.reviewer_ids = [(4, review.definition_id.delegate_id.id)]
        return reviews
