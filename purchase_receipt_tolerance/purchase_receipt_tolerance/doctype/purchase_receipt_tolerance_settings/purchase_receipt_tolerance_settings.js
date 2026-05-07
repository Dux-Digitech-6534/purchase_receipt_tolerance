frappe.ui.form.on('Purchase Receipt Tolerance Settings', {

    refresh: function(frm) {

        // Default: Global checked if both empty
        if (
            !frm.doc.enable_global_tolerance &&
            !frm.doc.enable_item_override
        ) {
            frm.set_value('enable_global_tolerance', 1);
        }

        toggle_fields(frm);
    },

    enable_global_tolerance: function(frm) {

        // Agar Global checked hua
        if (frm.doc.enable_global_tolerance) {

            // Item Override automatic uncheck
            frm.set_value('enable_item_override', 0);
        }

        toggle_fields(frm);
    },

    enable_item_override: function(frm) {

        // Agar Item Override checked hua
        if (frm.doc.enable_item_override) {

            // Global automatic uncheck
            frm.set_value('enable_global_tolerance', 0);

            // Global Percentage reset
            frm.set_value('global_tolerance_percentage', 0);
        }

        toggle_fields(frm);
    },

    global_tolerance_percentage: function(frm) {

        // Child table me default percentage update
        if (frm.doc.item_override_table) {

            frm.doc.item_override_table.forEach(row => {

                row.default_global_percentage =
                    frm.doc.global_tolerance_percentage || 0;
            });

            frm.refresh_field('item_override_table');
        }
    }
});

function toggle_fields(frm) {

    // =========================
    // Global Percentage Field
    // =========================

    frm.set_df_property(
        'global_tolerance_percentage',
        'hidden',
        !frm.doc.enable_global_tolerance
    );

    // =========================
    // Item Override Table
    // =========================

    frm.set_df_property(
        'item_override_table',
        'hidden',
        !frm.doc.enable_item_override
    );
}









// codex code

frappe.ui.form.on("Purchase Receipt Tolerance Settings", {
	refresh(frm) {
		enforce_single_tolerance_mode(frm);
		set_item_override_visibility(frm);
	},

	enable_global_tolerance(frm) {
		if (cint(frm.doc.enable_global_tolerance)) {
			frm.set_value("enable_item_override", 0);
		}
		set_item_override_visibility(frm);
	},

	enable_item_override(frm) {
		if (cint(frm.doc.enable_item_override)) {
			frm.set_value("enable_global_tolerance", 0);
		}
		set_item_override_visibility(frm);
	},

	global_tolerance_percentage(frm) {
		update_default_global_percentages(frm);
	},
});

frappe.ui.form.on("Purchase Receipt Tolerance Item", {
	item(frm, cdt, cdn) {
		set_default_global_percentage(frm, cdt, cdn);
	},

	item_override_table_add(frm, cdt, cdn) {
		set_default_global_percentage(frm, cdt, cdn);
	},
});

function enforce_single_tolerance_mode(frm) {
	if (cint(frm.doc.enable_global_tolerance) && cint(frm.doc.enable_item_override)) {
		frm.set_value("enable_item_override", 0);
	}
}

function set_item_override_visibility(frm) {
	frm.toggle_display("item_override_table", cint(frm.doc.enable_item_override));
}

function set_default_global_percentage(frm, cdt, cdn) {
	frappe.model.set_value(
		cdt,
		cdn,
		"default_global_percentage",
		flt(frm.doc.global_tolerance_percentage)
	);
}

function update_default_global_percentages(frm) {
	(frm.doc.item_override_table || []).forEach((row) => {
		if (row.item) {
			frappe.model.set_value(
				row.doctype,
				row.name,
				"default_global_percentage",
				flt(frm.doc.global_tolerance_percentage)
			);
		}
	});
}
