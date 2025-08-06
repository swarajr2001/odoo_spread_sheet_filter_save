/** @odoo-module **/
import { SpreadsheetCollaborativeChannel } from "@spreadsheet_edition/bundle/o_spreadsheet/collaborative/spreadsheet_collaborative_channel";

import { patch } from "@web/core/utils/patch";

patch(SpreadsheetCollaborativeChannel.prototype, {

    async save_filter(args) {
        console.log(this, "*****", args)
       await this.orm.call(this.resModel,'save_current_filter',[args, this.resId])
    },
});


