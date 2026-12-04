from odoo.tests import TransactionCase, new_test_user, tagged


@tagged("post_install", "-at_install")
class TestMenuGroups(TransactionCase):
    def test_manager_and_configuration_menus_follow_approval_groups(self):
        Menu = self.env["ir.ui.menu"]
        manager_menu = self.env.ref("approvals.approvals_menu_manager").id
        config_menu = self.env.ref("approvals.approvals_menu_config").id
        user = new_test_user(self.env, login="appr_menu_user", groups="approvals.group_approval_user")
        approver = new_test_user(self.env, login="appr_menu_all", groups="approvals.group_approval_manager_all")
        admin = new_test_user(self.env, login="appr_menu_admin", groups="approvals.group_approval_manager")
        user_menus = Menu.with_user(user)._visible_menu_ids()
        self.assertNotIn(manager_menu, user_menus)
        self.assertNotIn(config_menu, user_menus)
        self.assertIn(manager_menu, Menu.with_user(approver)._visible_menu_ids())
        self.assertNotIn(config_menu, Menu.with_user(approver)._visible_menu_ids())
        self.assertIn(config_menu, Menu.with_user(admin)._visible_menu_ids())
