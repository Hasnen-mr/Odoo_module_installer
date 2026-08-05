# -*- coding: utf-8 -*-
import logging

from odoo import _, fields, models
from odoo.exceptions import UserError

_logger = logging.getLogger(__name__)


class ModuleZipWizard(models.TransientModel):
    _name = 'module.zip.wizard'
    _description = 'Install Odoo Module from ZIP'

    zip_file = fields.Binary(string='Module ZIP', required=True)
    zip_filename = fields.Char(string='Filename')
    auto_install = fields.Boolean(
        string='Install / Upgrade after extract',
        default=True,
        help='If enabled, update the Apps list and install or upgrade the module.',
    )
    force_overwrite = fields.Boolean(
        string='Overwrite existing folder',
        default=False,
        help='Replace an existing module folder with the same technical name.',
    )
    note = fields.Text(string='Notes', readonly=True)

    def action_install_from_zip(self):
        self.ensure_one()
        if not self.zip_file:
            raise UserError(_('Please upload a ZIP file.'))

        # Placeholder flow — full extract/install logic comes next.
        # Expected steps:
        # 1) Decode ZIP bytes
        # 2) Validate single root module folder + __manifest__.py
        # 3) Extract into addons path
        # 4) Update module list
        # 5) button_immediate_install / button_immediate_upgrade
        # 6) Write module.zip.history

        history = self.env['module.zip.history'].create({
            'name': self.zip_filename or 'unknown.zip',
            'zip_filename': self.zip_filename,
            'state': 'uploaded',
            'message': 'ZIP uploaded. Extract & install logic not implemented yet.',
        })

        self.note = _(
            'ZIP received: %(filename)s\n'
            'History record #%(id)s created.\n'
            'Next: implement validate → extract → install.',
            filename=self.zip_filename or 'unknown.zip',
            id=history.id,
        )
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'module.zip.history',
            'res_id': history.id,
            'view_mode': 'form',
            'target': 'current',
        }
