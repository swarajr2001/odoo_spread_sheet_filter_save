# -*- coding: utf-8 -*-

import json
from odoo import api, fields, models

class DocumentsDocument(models.Model):
    _inherit = 'documents.document'

    default_filter = fields.Json(string='Default Filters', default='{}')

    @api.model
    def save_current_filter(self, kwargs, resId):
        print("SSSSSSSS", kwargs, resId)
        if kwargs and resId:
            spread_sheet = self.browse(resId)
            if not spread_sheet.exists():
                return
            # Step 1: Load the existing JSON from the field
            default_filter_str = spread_sheet.default_filter or '{}'
            try:
                default_filter_dict = json.loads(default_filter_str)
            except json.JSONDecodeError:
                default_filter_dict = {}
            # Step 2: Build key and update dict
            col = kwargs.get('col')
            row = kwargs.get('row')

            if col is None or row is None:
                print("Missing 'col' or 'row' in input")
                return
            key = f"col{col}row{row}"
            default_filter_dict[key] = kwargs
            # Step 3: Save updated JSON back to the field
            spread_sheet.write({
                'default_filter': json.dumps(default_filter_dict)
            })
    #         59f1c67d-5741
#           Sheet1

    @api.model
    def get_spreadsheet_filters(self, resId):
        if resId:
            spread_sheet = self.browse(resId)
            print("spreadsheet",spread_sheet)
            print("spreadsheet", spread_sheet.default_filter)
            default_filter_str = spread_sheet.default_filter or '{}'

            try:
                default_filter_dict = json.loads(default_filter_str)
            except json.JSONDecodeError:
                default_filter_dict = {}
            print(default_filter_dict)
            return default_filter_dict
