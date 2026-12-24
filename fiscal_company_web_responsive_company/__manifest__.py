# Copyright 2026-Today: Sylvain LE GAL - GRAP (http://www.grap.coop)
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).

{
    "name": "CAE - Web Responsive Company",
    "version": "16.0.1.0.0",
    "category": "CAE",
    "summary": "Glue Module between CAE and Web Responsive Company module",
    "author": "GRAP",
    "website": "https://github.com/grap/odoo-addons-cae",
    "license": "AGPL-3",
    "depends": ["fiscal_company_base", "web_responsive_company"],
    "installable": True,
    "auto_install": True,
    "post_init_hook": "post_init_hook",
}
