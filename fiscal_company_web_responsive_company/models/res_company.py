# Copyright 2026-Today: Sylvain LE GAL - GRAP (http://www.grap.coop)
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).

from odoo import api, fields, models


class ResCompany(models.Model):
    _inherit = "res.company"

    menu_background_color = fields.Char(
        compute="_compute_menu_background_color", store=True, readonly=False
    )

    @api.depends("fiscal_type")
    def _compute_menu_background_color(self):
        for company in self:
            if company.fiscal_type == "group":
                company.menu_background_color = self._fields[
                    "menu_background_color"
                ].default(self)
            elif company.fiscal_type == "normal":
                company.menu_background_color = "#FFFFA0"
            elif company.fiscal_type == "fiscal_mother":
                company.menu_background_color = "#FFA0FF"
            elif company.fiscal_type == "fiscal_child":
                company.menu_background_color = "#A0FFFF"
