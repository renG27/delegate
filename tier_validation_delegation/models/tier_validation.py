from odoo import api, models

class TierValidation(models.AbstractModel):
    _inherit = 'tier.validation'

    @api.depends('review_ids', 'review_ids.reviewer_ids')
    def _compute_reviewer_ids(self):
        # 1. Jalankan fungsi bawaan OCA
        super(TierValidation, self)._compute_reviewer_ids()
        
        # 2. Paksa tambahkan delegate ke antarmuka dokumen utama
        for rec in self:
            # Cari review yang masih pending
            pending_reviews = rec.review_ids.filtered(lambda r: r.status == 'pending')
            for review in pending_reviews:
                # Jika ada delegasi, tambahkan dia ke field reviewer_ids milik dokumen ini
                if review.definition_id.delegate_id:
                    rec.reviewer_ids |= review.definition_id.delegate_id
