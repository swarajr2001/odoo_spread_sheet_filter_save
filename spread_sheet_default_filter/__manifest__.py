# -*- coding: utf-8 -*-
{
    'name': "Spread Sheet Default Filter",
    'version': '17.0.1.0.0',
    'category': 'Customizations',
    'summary': 'Save Spread Sheet Default Filter In Odoo',
    'description': "Pure Fiji Label",
    'author': 'J2 Enterprise Resource Partners',
    'company': 'J2 Enterprise Resource Partners',
    'maintainer': 'J2 Enterprise Resource Partners',
    'website': "http://www.j2erp.com/",
    'depends': ['base', 'documents', 'spreadsheet'],
    'data': [

    ],
    'assets': {
        'spreadsheet.o_spreadsheet': [
            (
                'after',
                'spreadsheet/static/src/**/*.js',
                'spread_sheet_default_filter/static/src/js/filter_menu.js',
            ),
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
