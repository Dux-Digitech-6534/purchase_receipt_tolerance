import frappe
from frappe import _
from frappe.utils import flt

from erpnext.controllers.status_updater import get_allowance_for
from erpnext.stock.doctype.purchase_receipt.purchase_receipt import PurchaseReceipt as ERPNextPurchaseReceipt
from purchase_receipt_tolerance.validations.purchase_receipt_validation import (
    get_approved_tolerance_po_items,
    get_tolerance_percentage_for_item,
)


class PurchaseReceipt(ERPNextPurchaseReceipt):
    # begin: auto-generated types
    # This code is auto-generated. Do not modify anything in this block.

    from typing import TYPE_CHECKING

    if TYPE_CHECKING:
        from erpnext.accounts.doctype.pricing_rule_detail.pricing_rule_detail import PricingRuleDetail
        from erpnext.accounts.doctype.purchase_taxes_and_charges.purchase_taxes_and_charges import PurchaseTaxesandCharges
        from erpnext.buying.doctype.purchase_receipt_item_supplied.purchase_receipt_item_supplied import PurchaseReceiptItemSupplied
        from erpnext.stock.doctype.purchase_receipt_item.purchase_receipt_item import PurchaseReceiptItem
        from frappe.types import DF

        additional_discount_percentage: DF.Float
        address_display: DF.SmallText | None
        amended_from: DF.Link | None
        apply_discount_on: DF.Literal["", "Grand Total", "Net Total"]
        apply_putaway_rule: DF.Check
        auto_repeat: DF.Link | None
        base_discount_amount: DF.Currency
        base_grand_total: DF.Currency
        base_in_words: DF.Data | None
        base_net_total: DF.Currency
        base_rounded_total: DF.Currency
        base_rounding_adjustment: DF.Currency
        base_tax_withholding_net_total: DF.Currency
        base_taxes_and_charges_added: DF.Currency
        base_taxes_and_charges_deducted: DF.Currency
        base_total: DF.Currency
        base_total_taxes_and_charges: DF.Currency
        billing_address: DF.Link | None
        billing_address_display: DF.SmallText | None
        buying_price_list: DF.Link | None
        company: DF.Link
        contact_display: DF.SmallText | None
        contact_email: DF.SmallText | None
        contact_mobile: DF.SmallText | None
        contact_person: DF.Link | None
        conversion_rate: DF.Float
        cost_center: DF.Link | None
        currency: DF.Link
        custom_attachment: DF.Attach | None
        disable_rounded_total: DF.Check
        discount_amount: DF.Currency
        dispatch_address: DF.Link | None
        dispatch_address_display: DF.TextEditor | None
        grand_total: DF.Currency
        group_same_items: DF.Check
        ignore_pricing_rule: DF.Check
        in_words: DF.Data | None
        incoterm: DF.Link | None
        instructions: DF.SmallText | None
        inter_company_reference: DF.Link | None
        is_internal_supplier: DF.Check
        is_old_subcontracting_flow: DF.Check
        is_return: DF.Check
        is_subcontracted: DF.Check
        items: DF.Table[PurchaseReceiptItem]
        language: DF.Data | None
        letter_head: DF.Link | None
        lr_date: DF.Date | None
        lr_no: DF.Data | None
        named_place: DF.Data | None
        naming_series: DF.Literal["MAT-PRE-.YYYY.-", "MAT-PR-RET-.YYYY.-"]
        net_total: DF.Currency
        other_charges_calculation: DF.TextEditor | None
        per_billed: DF.Percent
        per_returned: DF.Percent
        plc_conversion_rate: DF.Float
        posting_date: DF.Date
        posting_time: DF.Time
        price_list_currency: DF.Link | None
        pricing_rules: DF.Table[PricingRuleDetail]
        project: DF.Link | None
        range: DF.Data | None
        rejected_warehouse: DF.Link | None
        remarks: DF.SmallText | None
        represents_company: DF.Link | None
        return_against: DF.Link | None
        rounded_total: DF.Currency
        rounding_adjustment: DF.Currency
        scan_barcode: DF.Data | None
        select_print_heading: DF.Link | None
        set_from_warehouse: DF.Link | None
        set_posting_time: DF.Check
        set_warehouse: DF.Link | None
        shipping_address: DF.Link | None
        shipping_address_display: DF.SmallText | None
        shipping_rule: DF.Link | None
        status: DF.Literal["", "Draft", "Partly Billed", "To Bill", "Completed", "Return", "Return Issued", "Cancelled", "Closed"]
        subcontracting_receipt: DF.Link | None
        supplied_items: DF.Table[PurchaseReceiptItemSupplied]
        supplier: DF.Link
        supplier_address: DF.Link | None
        supplier_delivery_note: DF.Data | None
        supplier_name: DF.Data | None
        supplier_warehouse: DF.Link | None
        tax_category: DF.Link | None
        tax_withholding_net_total: DF.Currency
        taxes: DF.Table[PurchaseTaxesandCharges]
        taxes_and_charges: DF.Link | None
        taxes_and_charges_added: DF.Currency
        taxes_and_charges_deducted: DF.Currency
        tc_name: DF.Link | None
        terms: DF.TextEditor | None
        title: DF.Data | None
        total: DF.Currency
        total_net_weight: DF.Float
        total_qty: DF.Float
        total_taxes_and_charges: DF.Currency
        transporter_name: DF.Data | None
    # end: auto-generated types
    def check_overflow_with_allowance(self, item, args):
        if not self._is_purchase_order_receipt_qty_check(args):
            return super().check_overflow_with_allowance(item, args)

        custom_allowance = get_tolerance_percentage_for_item(item.get("item_code"))
        if custom_allowance is None:
            return super().check_overflow_with_allowance(item, args)

        qty_or_amount = "qty" if "qty" in args["target_ref_field"] else "amount"
        (
            core_allowance,
            self.item_allowance,
            self.global_qty_allowance,
            self.global_amount_allowance,
        ) = get_allowance_for(
            item["item_code"],
            self.item_allowance,
            self.global_qty_allowance,
            self.global_amount_allowance,
            qty_or_amount,
        )

        allowance = max(flt(core_allowance), flt(custom_allowance))
        role = frappe.db.get_single_value("Stock Settings", "role_allowed_to_over_deliver_receive")
        overflow_percent = (
            (item[args["target_field"]] - item[args["target_ref_field"]])
            / item[args["target_ref_field"]]
        ) * 100

        if overflow_percent - allowance > 0.01:
            item["max_allowed"] = flt(item[args["target_ref_field"]] * (100 + allowance) / 100)
            item["reduce_by"] = item[args["target_field"]] - item["max_allowed"]

            if role not in frappe.get_roles():
                self.limits_crossed_error(args, item, qty_or_amount)
            else:
                self.warn_about_bypassing_with_role(item, qty_or_amount, role)

    def validate_rate_with_reference_doc(self, ref_details):
        approved_tolerance_po_items = get_approved_tolerance_po_items(self)
        if not approved_tolerance_po_items:
            return super().validate_rate_with_reference_doc(ref_details)

        action, role_allowed_to_override = frappe.get_cached_value(
            "Buying Settings", "None", ["maintain_same_rate_action", "role_to_override_stop_action"]
        )

        stop_actions = []
        for ref_dt, ref_dn_field, ref_link_field in ref_details:
            reference_names = [row.get(ref_link_field) for row in self.get("items") if row.get(ref_link_field)]
            reference_details = self.get_reference_details(reference_names, ref_dt + " Item")

            for row in self.get("items"):
                if not row.get(ref_link_field):
                    continue

                ref_rate = reference_details.get(row.get(ref_link_field))
                if ref_rate is None or abs(flt(row.rate - ref_rate, row.precision("rate"))) < 0.01:
                    continue

                if self._is_tolerance_approved_rate_bypass_row(
                    row, ref_dt, ref_link_field, approved_tolerance_po_items
                ):
                    continue

                if action == "Stop":
                    if role_allowed_to_override not in frappe.get_roles():
                        stop_actions.append(
                            _("Row #{0}: Rate must be same as {1}: {2} ({3} / {4})").format(
                                row.idx, ref_dt, row.get(ref_dn_field), row.rate, ref_rate
                            )
                        )
                else:
                    frappe.msgprint(
                        _("Row #{0}: Rate must be same as {1}: {2} ({3} / {4})").format(
                            row.idx, ref_dt, row.get(ref_dn_field), row.rate, ref_rate
                        ),
                        title=_("Warning"),
                        indicator="orange",
                    )

        if stop_actions:
            frappe.throw(stop_actions, as_list=True)

    def _is_purchase_order_receipt_qty_check(self, args):
        return (
            self.doctype == "Purchase Receipt"
            and not self.get("is_return")
            and args.get("target_dt") == "Purchase Order Item"
            and args.get("target_ref_field") == "qty"
            and args.get("target_field") == "received_qty"
            and args.get("overflow_type") == "receipt"
        )

    def _is_tolerance_approved_rate_bypass_row(
        self, row, ref_dt, ref_link_field, approved_tolerance_po_items
    ):
        return (
            self.doctype == "Purchase Receipt"
            and ref_dt == "Purchase Order"
            and ref_link_field == "purchase_order_item"
            and row.get("purchase_order_item") in approved_tolerance_po_items
        )
