# Odoo Module Installer from Zip (`sm_module_zip_installer`)

Upload a `.zip` Odoo module from the backend UI, validate structure, extract into the addons path, and install/upgrade it — without SSH or manual file copy.

## Repository layout (Odoo Apps Store)

```text
module_zip_installer/              ← git repository root
└── sm_module_zip_installer/       ← Odoo module folder (required)
    ├── __init__.py
    ├── __manifest__.py
    ├── models/
    ├── wizard/
    ├── views/
    ├── security/
    └── static/description/
```

Register on Apps Store as:

```text
ssh://git@github.com/<you>/<repo>.git#19.0
```

## Features (MVP)

- Upload module ZIP from Odoo UI
- Validate `__manifest__.py` / `__init__.py` and root folder name
- Extract into configured addons directory
- Install or upgrade via `ir.module.module`
- Install history / audit log

## Requirements

- Odoo 19.0 (also plan branches `18.0`, `17.0`)
- Admin access (module install rights)
- Server filesystem write access to the addons path

## Local install

1. Add this repo to your Odoo addons path (or symlink `sm_module_zip_installer`).
2. Update Apps List → install **Module Installer from Zip**.
3. Open **Apps → Module Zip Installer**.
