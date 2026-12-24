# Copyright 2026-Today: Sylvain LE GAL - GRAP (http://www.grap.coop)
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).

import logging

from odoo import SUPERUSER_ID, api

_logger = logging.getLogger(__name__)


def post_init_hook(cr, registry):
    _logger.info("Recompute background color for all companies ...")
    env = api.Environment(cr, SUPERUSER_ID, {})
    env["res.company"].search([])._compute_menu_background_color()
