import frappe
from frappe import _
from frappe.utils import flt

SETTINGS_DOCTYPE = "Purchase Receipt Tolerance Settings"


def validate_tolerance(doc, method=None):
	if doc.get("is_return"):
		return

	settings = _get_settings()
	if not settings:
		return

	enable_global = bool(settings.get("enable_global_tolerance"))
	enable_override = bool(settings.get("enable_item_override"))
	global_percentage = flt(settings.get("global_tolerance_percentage"))

	_validate_percentage(global_percentage, _("Global Tolerance Percentage"))

	overrides = _get_item_overrides(settings) if enable_override else {}
	if not enable_global and not overrides:
		return

	current_qty_by_po_item = _get_current_qty_by_po_item(doc)
	if not current_qty_by_po_item:
		return

	po_items = _get_purchase_order_items(current_qty_by_po_item)

	for po_item_name, current_qty in current_qty_by_po_item.items():
		po_item = po_items.get(po_item_name)
		if not po_item:
			continue

		item_code = po_item.item_code
		tolerance_percentage = _get_tolerance_percentage(
			item_code=item_code,
			enable_global=enable_global,
			global_percentage=global_percentage,
			overrides=overrides,
		)
		if tolerance_percentage is None:
			continue

		_validate_percentage(tolerance_percentage, _("Tolerance Percentage"))

		po_qty = flt(po_item.qty)
		already_received_qty = flt(po_item.received_qty)
		final_receipt_qty = already_received_qty + flt(current_qty)
		allowed_qty = po_qty + (po_qty * tolerance_percentage / 100)

		if final_receipt_qty - allowed_qty > 0.000001:
			_throw_tolerance_error(
				item_code=item_code,
				purchase_order=po_item.parent,
				po_qty=po_qty,
				allowed_qty=allowed_qty,
				current_receipt_qty=final_receipt_qty,
				tolerance_percentage=tolerance_percentage,
			)


def _get_settings():
	if not frappe.db.exists("DocType", SETTINGS_DOCTYPE):
		return None

	try:
		return frappe.get_single(SETTINGS_DOCTYPE)
	except frappe.DoesNotExistError:
		return None


def _get_item_overrides(settings):
	overrides = {}
	for row in settings.get("item_override_table") or []:
		if not row.item:
			continue

		percentage = flt(row.override_percentage)
		_validate_percentage(percentage, _("Override Percentage for Item {0}").format(row.item))
		overrides[row.item] = percentage

	return overrides


def _get_current_qty_by_po_item(doc):
	qty_by_po_item = {}
	for row in doc.get("items") or []:
		po_item = row.get("purchase_order_item")
		if not po_item:
			continue

		current_qty = flt(row.get("received_qty"))
		if not current_qty:
			current_qty = flt(row.get("qty"))

		qty_by_po_item[po_item] = qty_by_po_item.get(po_item, 0) + current_qty

	return qty_by_po_item


def _get_purchase_order_items(current_qty_by_po_item):
	po_item_names = list(current_qty_by_po_item)
	rows = frappe.get_all(
		"Purchase Order Item",
		filters={"name": ["in", po_item_names]},
		fields=["name", "parent", "item_code", "qty", "received_qty"],
	)
	return {row.name: row for row in rows}


def _get_tolerance_percentage(item_code, enable_global, global_percentage, overrides):
	if item_code in overrides:
		return overrides[item_code]

	if enable_global:
		return global_percentage

	return None


def _validate_percentage(value, label):
	if flt(value) < 0:
		frappe.throw(_("{0} cannot be negative.").format(label))


def _throw_tolerance_error(
	item_code,
	purchase_order,
	po_qty,
	allowed_qty,
	current_receipt_qty,
	tolerance_percentage,
):
	frappe.throw(
		_(
			"Item exceeds allowed Purchase Receipt tolerance.<br><br>"
			"Item: {0}<br>"
			"Purchase Order: {1}<br>"
			"PO Qty: {2}<br>"
			"Allowed Qty: {3}<br>"
			"Current Receipt Qty: {4}<br>"
			"Tolerance: {5}%"
		).format(
			frappe.bold(item_code),
			frappe.bold(purchase_order),
			flt(po_qty),
			flt(allowed_qty),
			flt(current_receipt_qty),
			flt(tolerance_percentage),
		),
		title=_("Purchase Receipt Tolerance Exceeded"),
	)

def get_approved_tolerance_po_items(doc):
	settings = _get_settings()
	if doc.get("is_return") or not settings:
		return set()

	enable_global = bool(settings.get("enable_global_tolerance"))
	enable_override = bool(settings.get("enable_item_override"))
	global_percentage = flt(settings.get("global_tolerance_percentage"))

	_validate_percentage(global_percentage, _("Global Tolerance Percentage"))

	overrides = _get_item_overrides(settings) if enable_override else {}
	if not enable_global and not overrides:
		return set()

	current_qty_by_po_item = _get_current_qty_by_po_item(doc)
	if not current_qty_by_po_item:
		return set()

	po_items = _get_purchase_order_items(current_qty_by_po_item)
	approved_po_items = set()

	for po_item_name, current_qty in current_qty_by_po_item.items():
		po_item = po_items.get(po_item_name)
		if not po_item:
			continue

		tolerance_percentage = _get_tolerance_percentage(
			item_code=po_item.item_code,
			enable_global=enable_global,
			global_percentage=global_percentage,
			overrides=overrides,
		)
		if tolerance_percentage is None:
			continue

		_validate_percentage(tolerance_percentage, _("Tolerance Percentage"))

		po_qty = flt(po_item.qty)
		final_receipt_qty = flt(po_item.received_qty) + flt(current_qty)
		allowed_qty = po_qty + (po_qty * tolerance_percentage / 100)

		if final_receipt_qty - po_qty > 0.000001 and final_receipt_qty - allowed_qty <= 0.000001:
			approved_po_items.add(po_item_name)

	return approved_po_items


def get_tolerance_percentage_for_item(item_code):
    settings = _get_settings()
    if not settings:
        return None

    enable_global = bool(settings.get("enable_global_tolerance"))
    enable_override = bool(settings.get("enable_item_override"))
    global_percentage = flt(settings.get("global_tolerance_percentage"))

    _validate_percentage(global_percentage, _("Global Tolerance Percentage"))

    overrides = _get_item_overrides(settings) if enable_override else {}
    return _get_tolerance_percentage(
        item_code=item_code,
        enable_global=enable_global,
        global_percentage=global_percentage,
        overrides=overrides,
    )
