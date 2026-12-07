# Copyright (C) 2013-Today: GRAP (http://www.grap.coop)
# @author: Julien WESTE
# @author: Sylvain LE GAL
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).

from odoo import fields, models


class AccountPayment(models.Model):
    _name = "account.payment"
    _inherit = [
        "account.payment",
        "fiscal.company.check.company.mixin",
    ]

    _fiscal_company_forbid_fiscal_type = ["group"]

    partner_id = fields.Many2one(check_company=False)

    destination_account_id = fields.Many2one(check_company=False)

    outstanding_account_id = fields.Many2one(check_company=False)

    partner_bank_id = fields.Many2one(check_company=False)
