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
