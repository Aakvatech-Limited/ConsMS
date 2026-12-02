app_name = "consms"
app_title = "Construction Management"
app_publisher = "Sydney Kibanga"
app_description = "Construction project management"
app_email = "skibanga@aakvatech.com"
app_license = "mit"
app_icon = "octicon octicon-tools"
app_color = "#F4A30B"

# Apps
# ------------------

required_apps = ["erpnext"]

# The Construction MS tile on the apps screen
add_to_apps_screen = [
	{
		"name": "consms",
		"logo": "/assets/consms/images/consms-logo.svg",
		"title": "Construction MS",
		"route": "/app/construction-ms",
	}
]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/consms/css/consms.css"
# app_include_js = "/assets/consms/js/consms.js"

# include js, css files in header of web template
# web_include_css = "/assets/consms/css/consms.css"
# web_include_js = "/assets/consms/js/consms.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "consms/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
doctype_js = {
	"Material Request": "public/js/material_request.js",
	"Purchase Order": "public/js/purchase_order.js",
	"Project": "public/js/project.js",
	"Task": "public/js/task.js",
}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "consms/public/icons.svg"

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
jinja = {
	"methods": ["consms.construction_management.ipc.get_ipc_print_data"],
}

# Installation
# ------------

# before_install = "consms.install.before_install"
# after_install = "consms.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "consms.uninstall.before_uninstall"
# after_uninstall = "consms.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "consms.utils.before_app_install"
# after_app_install = "consms.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "consms.utils.before_app_uninstall"
# after_app_uninstall = "consms.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "consms.notifications.get_notification_config"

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

doc_events = {
	"Material Request": {
		"validate": "consms.budget_control.warn",
		"before_submit": "consms.budget_control.enforce",
		"on_submit": "consms.material_request.update_budget_requested_qty",
		"on_cancel": "consms.material_request.update_budget_requested_qty",
	},
	"Purchase Order": {
		"validate": "consms.budget_control.warn",
		"before_submit": "consms.budget_control.enforce",
	},
	"Task": {
		"on_update": "consms.construction_management.tasks.update_works_execution_from_task",
	},
	"Communication": {
		"after_insert": "consms.construction_management.doctype.bf_extension_of_time.bf_extension_of_time.record_sent_request",
	},
}

after_migrate = [
	"consms.custom_fields.create_custom_fields",
	"consms.setup.after_migrate",
]

# Scheduled Tasks
# ---------------

scheduler_events = {
	"daily": [
		"consms.construction_management.reminders.send_expiry_reminders",
	],
}

# scheduler_events = {
# 	"all": [
# 		"consms.tasks.all"
# 	],
# 	"daily": [
# 		"consms.tasks.daily"
# 	],
# 	"hourly": [
# 		"consms.tasks.hourly"
# 	],
# 	"weekly": [
# 		"consms.tasks.weekly"
# 	],
# 	"monthly": [
# 		"consms.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "consms.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "consms.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "consms.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["consms.utils.before_request"]
# after_request = ["consms.utils.after_request"]

# Job Events
# ----------
# before_job = ["consms.utils.before_job"]
# after_job = ["consms.utils.after_job"]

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
# 	"consms.auth.validate"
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


override_doctype_dashboards = {
	"Project": "consms.setup.get_project_dashboard",
	"Material Request": "consms.setup.get_material_request_dashboard",
	"Customer": "consms.setup.get_customer_dashboard",
	"Supplier": "consms.setup.get_supplier_dashboard",
	"Task": "consms.setup.get_task_dashboard",
}
