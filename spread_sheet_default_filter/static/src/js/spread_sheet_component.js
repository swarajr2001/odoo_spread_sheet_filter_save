/** @odoo-module */

import { SpreadsheetComponent } from "@spreadsheet_edition/bundle/actions/spreadsheet_component";
import { patch } from '@web/core/utils/patch';
import { onWillStart } from "@odoo/owl";

patch(SpreadsheetComponent.prototype, {
    setup(...args) {
        super.setup(...args);
        onWillStart(async () => {
            const filters = await this.orm.call('documents.document', 'get_spreadsheet_filters', [this.__owl__.parent.props.action.params.spreadsheet_id])
            Object.values(filters).forEach((val) => {
                this.props.model.dispatch("UPDATE_FILTER", {
                   ...val
                });
            })
        });

    },
});
