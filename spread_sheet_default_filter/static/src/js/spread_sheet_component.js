/** @odoo-module */

import { SpreadsheetComponent } from "@spreadsheet/actions/spreadsheet_component";
import { patch } from '@web/core/utils/patch';
import { onWillStart } from "@odoo/owl";
import { useService } from "@web/core/utils/hooks";
import { Spreadsheet, Model } from "@odoo/o-spreadsheet";

patch(Model.prototype, {
    dispatchToHandlers(handlers, command) {
        console.log(command)
        if (command.type === "UPDATE_FILTER") {
            this.session.transportService.save_filter({...command, type:"FilterMenu"})
        }
        return super.dispatchToHandlers(handlers, command)
    },
});


patch(SpreadsheetComponent.prototype, {
    setup(...args) {
        this.orm = useService("orm");
        super.setup(...args);
        onWillStart(async () => {
            const resId = [this.__owl__.parent.props.action.params["spreadsheet_id"]]
            const filters = await this.orm.call('documents.document', 'get_spreadsheet_filters', resId)
            Object.values(filters).forEach((val) => {
                this.props.model.dispatch("UPDATE_FILTER", {
                   ...val
                });
            })
        });

    },
});


