/** @odoo-module **/

import { listView } from "@web/views/list/list_view";
import { ListController } from "@web/views/list/list_controller";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

export class ModuleZipHistoryListController extends ListController {
    setup() {
        super.setup();
        this.actionService = useService("action");
    }

    get isHistoryEmpty() {
        const root = this.model?.root;
        return !root || !root.records || root.records.length === 0;
    }

    get addButtonLabel() {
        return this.isHistoryEmpty ? "Add Module" : "Add ZIP";
    }

    async onClickAddZip() {
        await this.actionService.doAction(
            "sm_module_zip_installer.action_module_zip_wizard",
            {
                onClose: async () => {
                    if (this.model) {
                        await this.model.load();
                    }
                },
            }
        );
    }
}

export const moduleZipHistoryListView = {
    ...listView,
    Controller: ModuleZipHistoryListController,
    buttonTemplate: "sm_module_zip_installer.ModuleZipHistoryListView.Buttons",
};

registry.category("views").add("module_zip_history_list", moduleZipHistoryListView);
