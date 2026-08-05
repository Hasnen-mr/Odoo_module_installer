# -*- coding: utf-8 -*-
import logging

from odoo import _, fields, models
from odoo.exceptions import UserError

_logger = logging.getLogger(__name__)


class ModuleZipWizard(models.TransientModel):
    _name = 'module.zip.wizard'
    _description = 'Install Module from ZIP'

    zip_file = fields.Binary(string='ZIP File', required=True)
    zip_filename = fields.Char(string='Filename')
    auto_install = fields.Boolean(
        string='Install after extract',
        default=True,
        help='Update the Apps list and install or upgrade the module after extraction.',
    )
    force_overwrite = fields.Boolean(
        string='Overwrite existing',
        default=True,
        help='Replace an existing module folder with the same technical name.',
    )
    note = fields.Text(string='Notes', readonly=True)

    def action_install_from_zip(self):
        self.ensure_one()
        if not self.zip_file:
            raise UserError(_('Please select a ZIP file containing the Odoo module to install.'))

        # Placeholder — full validate/extract/install comes next.
        module_name = (self.zip_filename or 'unknown').replace('.zip', '').strip() or 'unknown'
        history = self.env['module.zip.history'].create({
            'name': module_name,
            'zip_filename': self.zip_filename,
            'state': 'uploaded',
            'install_date': fields.Datetime.now(),
            'message': _('ZIP uploaded. Extract & install logic not implemented yet.'),
        })

        return {
            'type': 'ir.actions.act_window',
            'name': _('ZIP Install History'),
            'res_model': 'module.zip.history',
            'view_mode': 'list,form',
            'domain': [('id', '=', history.id)],
            'target': 'current',
        }
