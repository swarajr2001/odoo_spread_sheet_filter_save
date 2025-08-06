# -*- coding: utf-8 -*-
{
    'name': "Spread Sheet Default Filter",
    'version': '18.0.1.0.0',
    'summary': 'Save Spread Sheet Default Filter In Odoo',
    'description': "Spreadsheet Filter",
    'author': 'The Lange Companies',
    'depends': ['base', 'documents', 'spreadsheet', 'web'],
    'assets': {
        'spreadsheet.o_spreadsheet': [
            'spread_sheet_default_filter/static/src/js/spreadsheet_collaborative_channel.js',
            'spread_sheet_default_filter/static/src/js/spread_sheet_component.js',
        ],
    },
    'images': [
    ],
    'license': '',
    'installable': True,
    'auto_install': False,
    'application': False,
}
