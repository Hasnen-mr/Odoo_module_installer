# -*- coding: utf-8 -*-
from odoo import api, fields, models
from odoo.exceptions import UserError
from odoo.tools import html_escape


class ModuleZipContactUs(models.TransientModel):
    _name = 'module.zip.contact'
    _description = 'Contact Us / Help / Privacy'

    section = fields.Selection(
        [
            ('contact', 'Contact Us'),
            ('help', 'Help'),
            ('privacy', 'Privacy & Terms'),
            ('products', 'Our Other Products'),
        ],
        string='Section',
        default='contact',
        required=True,
    )

    # Contact details (display)
    company_name = fields.Char(default='Solutions Master', readonly=True)
    support_email = fields.Char(default='developer.lifetips@gmail.com', readonly=True)
    website = fields.Char(default='https://extension.mybroadcast.online', readonly=True)

    # Help form
    help_name = fields.Char(string='Your Name')
    help_email = fields.Char(string='Your Email')
    help_subject = fields.Char(string='Subject', default='Module ZIP Installer — Support')
    help_message = fields.Text(string='Message')

    @api.model
    def default_get(self, fields_list):
        values = super().default_get(fields_list)
        user = self.env.user
        if 'help_name' in fields_list:
            values['help_name'] = user.name
        if 'help_email' in fields_list:
            values['help_email'] = user.email or user.partner_id.email or ''
        section = self.env.context.get('module_zip_section')
        if section and 'section' in fields_list:
            values['section'] = section
        return values

    @api.model
    def action_open(self, section='contact'):
        wizard = self.create({'section': section or 'contact'})
        titles = {
            'contact': 'Contact Us',
            'help': 'Help',
            'privacy': 'Privacy & Terms',
            'products': 'Our Other Products',
        }
        return {
            'type': 'ir.actions.act_window',
            'name': titles.get(section, 'Contact Us'),
            'res_model': 'module.zip.contact',
            'res_id': wizard.id,
            'view_mode': 'form',
            'target': 'current',
            'context': {'module_zip_section': section},
        }

    def action_open_contact(self):
        return self.action_open('contact')

    def action_open_help(self):
        return self.action_open('help')

    def action_open_privacy(self):
        return self.action_open('privacy')

    def action_open_products(self):
        return self.action_open('products')

    def action_submit_help(self):
        self.ensure_one()
        email = (self.help_email or '').strip()
        message = (self.help_message or '').strip()
        if not email:
            raise UserError('Please enter your email address.')
        if not message:
            raise UserError('Please describe your question or issue.')

        body = (
            f"Name: {self.help_name or '-'}\n"
            f"Email: {email}\n"
            f"Subject: {self.help_subject or '-'}\n\n"
            f"{message}"
        )
        mail_values = {
            'subject': self.help_subject or 'Module ZIP Installer — Support',
            'body_html': f'<pre>{html_escape(body)}</pre>',
            'email_to': 'developer.lifetips@gmail.com',
            'email_from': self.env.user.email_formatted or email,
            'reply_to': email,
            'auto_delete': True,
        }
        self.env['mail.mail'].sudo().create(mail_values).send()
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Message sent',
                'message': 'Thanks! We will reply to %s soon.' % email,
                'type': 'success',
                'sticky': False,
            },
        }
