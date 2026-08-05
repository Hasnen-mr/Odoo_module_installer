# -*- coding: utf-8 -*-
from odoo import fields, models


class ModuleZipHistory(models.Model):
    _name = 'module.zip.history'
    _description = 'Module ZIP Install History'
    _order = 'create_date desc'

    name = fields.Char(string='Module Technical Name', required=True, index=True)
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
    )
    version = fields.Char(string='Manifest Version')
    addons_path = fields.Char(string='Extract Path')
    message = fields.Text(string='Log / Message')
    user_id = fields.Many2one(
        'res.users',
        string='Installed By',
        default=lambda self: self.env.user,
        required=True,
    )
