# -*- coding: utf-8 -*-
{
    'name': "Odoo Module Installer from Zip | Upload & Install Addon ZIP",

    'summary': "Upload an Odoo module ZIP from the backend, validate structure, extract to addons path, then install or upgrade — no SSH required.",

    'description': """
Odoo Module Installer from Zip
==============================

Upload a custom Odoo module as a .zip file from the backend UI.
The module validates folder structure (__manifest__.py), extracts into
the configured addons path, and installs or upgrades the addon.

Key features
------------
* Upload module ZIP from Odoo backend
* Validate module folder + __manifest__.py / __init__.py
* Extract into addons path
* Install or upgrade via Apps (ir.module.module)
* Install history / audit trail
* Admin-only security

Use cases
---------
* Install purchased Apps Store ZIPs on Odoo.sh / VPS without SSH
* Deploy custom modules for clients from a zip package
* Quickly test private modules on staging

Technical name: sm_module_zip_installer
    """,

    'author': "Solutions Master",
    'website': "https://extension.mybroadcast.online",
    'support': "developer.lifetips@gmail.com",
    'category': 'Extra Tools',
    'version': '19.0.1.0.0',
    'license': 'LGPL-3',

    'depends': ['base', 'web'],

    'data': [
        'security/ir.model.access.csv',
        'views/module_zip_history_views.xml',
        'views/module_zip_wizard_views.xml',
        'views/menus.xml',
    ],

    'images': [
        'static/description/banner.png',
    ],

    'installable': True,
    'application': True,
    'auto_install': False,
}
