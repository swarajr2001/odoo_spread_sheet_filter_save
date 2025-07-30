/** @odoo-module **/
console.log("sdfghjkldfghjk")
import { SpreadsheetCollaborativeChannel } from "@spreadsheet_edition/bundle/o_spreadsheet/collaborative/spreadsheet_collaborative_channel";

import { patch } from "@web/core/utils/patch";

patch(SpreadsheetCollaborativeChannel.prototype, {
    /**
     * Simulate the `systray_get_integrations` route response to render StatusMenu
     * @override
     */
    async save_filter(args) {
       await this.orm.call(this.resModel,'save_current_filter',[args, this.resId])
    },
});


