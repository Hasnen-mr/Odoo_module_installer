# -*- coding: utf-8 -*-
from odoo import fields, models


class ModuleZipHistory(models.Model):
    _name = 'module.zip.history'
    _description = 'ZIP Install History'
    _order = 'install_date desc, id desc'
    _rec_name = 'name'

    name = fields.Char(string='Module Name', required=True, index=True)
    zip_filename = fields.Char(string='ZIP Filename')
    state = fields.Selection(
        [
            ('uploaded', 'Uploaded'),
            ('validated', 'Validated'),
            ('extracted', 'Extracted'),
            ('installed', 'Installed'),
            ('upgraded', 'Upgraded'),
            ('failed', 'Failed'),
        ],
        string='Status',
        default='uploaded',
        required=True,
        index=True,
    )
    version = fields.Char(string='Version')
    addons_path = fields.Char(string='Extract Path')
    message = fields.Text(string='Log / Message')
    user_id = fields.Many2one(
        'res.users',
        string='User',
        default=lambda self: self.env.user,
        required=True,
        index=True,
    )
    install_date = fields.Datetime(
        string='Date',
        default=fields.Datetime.now,
        required=True,
        index=True,
    )

    def action_open_zip_wizard(self):
        """Open Install Module from ZIP wizard (Add ZIP / Add Module)."""
        return self.env['ir.actions.act_window']._for_xml_id(
            'sm_module_zip_installer.action_module_zip_wizard'
        )
