app_name = "purchase_receipt_tolerance"
app_title = "Purchase Receipt Tolerance"
app_publisher = "Dux DigiTech"
app_description = "Purchase Receipt tolerance control for ERPNext Purchase Receipts"
app_email = "support@duxdigitech.in"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "purchase_receipt_tolerance",
# 		"logo": "/assets/purchase_receipt_tolerance/logo.png",
# 		"title": "Purchase Receipt Tolerance",
# 		"route": "/purchase_receipt_tolerance",
# 		"has_permission": "purchase_receipt_tolerance.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/purchase_receipt_tolerance/css/purchase_receipt_tolerance.css"
# app_include_js = "/assets/purchase_receipt_tolerance/js/purchase_receipt_tolerance.js"

# include js, css files in header of web template
# web_include_css = "/assets/purchase_receipt_tolerance/css/purchase_receipt_tolerance.css"
# web_include_js = "/assets/purchase_receipt_tolerance/js/purchase_receipt_tolerance.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "purchase_receipt_tolerance/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "purchase_receipt_tolerance/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "purchase_receipt_tolerance.utils.jinja_methods",
# 	"filters": "purchase_receipt_tolerance.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "purchase_receipt_tolerance.install.before_install"
# after_install = "purchase_receipt_tolerance.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "purchase_receipt_tolerance.uninstall.before_uninstall"
# after_uninstall = "purchase_receipt_tolerance.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "purchase_receipt_tolerance.utils.before_app_install"
# after_app_install = "purchase_receipt_tolerance.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "purchase_receipt_tolerance.utils.before_app_uninstall"
# after_app_uninstall = "purchase_receipt_tolerance.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "purchase_receipt_tolerance.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"purchase_receipt_tolerance.tasks.all"
# 	],
# 	"daily": [
# 		"purchase_receipt_tolerance.tasks.daily"
# 	],
# 	"hourly": [
# 		"purchase_receipt_tolerance.tasks.hourly"
# 	],
# 	"weekly": [
# 		"purchase_receipt_tolerance.tasks.weekly"
# 	],
# 	"monthly": [
# 		"purchase_receipt_tolerance.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "purchase_receipt_tolerance.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "purchase_receipt_tolerance.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "purchase_receipt_tolerance.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["purchase_receipt_tolerance.utils.before_request"]
# after_request = ["purchase_receipt_tolerance.utils.after_request"]

# Job Events
# ----------
# before_job = ["purchase_receipt_tolerance.utils.before_job"]
# after_job = ["purchase_receipt_tolerance.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"purchase_receipt_tolerance.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []

override_doctype_class = {
	"Purchase Receipt": "purchase_receipt_tolerance.overrides.purchase_receipt.PurchaseReceipt",
}

# Purchase Receipt Tolerance
doc_events = {
	"Purchase Receipt": {
		"validate": "purchase_receipt_tolerance.validations.purchase_receipt_validation.validate_tolerance",
	}
}

fixtures = []
