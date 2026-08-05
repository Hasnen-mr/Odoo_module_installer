# -*- coding: utf-8 -*-
{
    'name': "Odoo Module Installer from Zip | Upload & Install Addon ZIP",

    'summary': "Easy to use for non-tech person: upload an Odoo module ZIP from the backend, validate, extract, and install — no SSH required.",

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
* Easy for non-tech / first-time Odoo users
* Handholding support for 3-5 module installs (email / guided setup)

Use cases
---------
* Install purchased Apps Store ZIPs on Odoo.sh / VPS without SSH
* Deploy custom modules for clients from a zip package
* Quickly test private modules on staging
* Get personal help installing your first 3-5 modules

Technical name: sm_module_zip_installer

Support
-------
Email: developer.lifetips@gmail.com
Website: https://extension.mybroadcast.online
Handholding: 3-5 module installs included with license
    """,

    'author': "Solutions Master",
    'website': "https://extension.mybroadcast.online",
    'support': "developer.lifetips@gmail.com",
    'category': 'Extra Tools',
    'version': '15.0.1.0.1',
    'license': 'LGPL-3',
    'price': 20.00,
    'currency': 'USD',

    'depends': ['base', 'web', 'mail'],

    'data': [
        'security/ir.model.access.csv',
        'views/module_zip_history_views.xml',
        'views/module_zip_wizard_views.xml',
        'views/module_zip_contact_views.xml',
        'views/menus.xml',
    ],
    'demo': [
        'data/demo_history.xml',
    ],

    'assets': {
        'web.assets_backend': [
            'sm_module_zip_installer/static/src/scss/module_zip_installer.scss',
            'sm_module_zip_installer/static/src/js/module_zip_history_list.js',
            'sm_module_zip_installer/static/src/xml/module_zip_history_list.xml',
        ],
    },

    'images': [
        'static/description/main_screenshot.png',
        'static/description/banner.png',
        'static/description/cover.png',
        'static/description/product_overview.png',
        'static/description/screenshot_upload.png',
        'static/description/screenshot_history.png',
    ],

    'installable': True,
    'application': True,
    'auto_install': False,
}
