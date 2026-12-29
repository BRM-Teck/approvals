from odoo.exceptions import AccessError
from odoo.tests import tagged
from odoo.tests.common import new_test_user

from odoo.addons.account.tests.common import AccountTestInvoicingCommon


@tagged('post_install', '-at_install')
class TestAccessWithoutApprovals(AccountTestInvoicingCommon):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.accountant = new_test_user(
            cls.env, login='accountant_no_approvals', groups='account.group_account_manager',
            company_id=cls.env.company.id, company_ids=[(6, 0, cls.env.company.ids)],
        )

    def test_invoice_opens_but_posting_stays_restricted(self):
        invoice = self.init_invoice('in_invoice', products=self.product_a).with_user(self.accountant)
        invoice.invalidate_recordset()
        self.assertFalse(invoice.read(['is_approval_user'])[0]['is_approval_user'])
        with self.assertRaises(AccessError):
            invoice.action_post()
        self.assertEqual(invoice.state, 'draft')

    def test_payment_opens_but_posting_stays_restricted(self):
        payment = self.env['account.payment'].create({
            'payment_type': 'outbound', 'partner_type': 'supplier',
            'partner_id': self.partner_a.id, 'amount': 10.0,
        }).with_user(self.accountant)
        payment.invalidate_recordset()
        self.assertFalse(payment.read(['is_approval_user'])[0]['is_approval_user'])
        with self.assertRaises(AccessError):
            payment.action_post()
