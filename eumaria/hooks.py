app_name = "eumaria"
app_title = "Eumaria"
app_publisher = "KAINOTOMO PH LTD"
app_description = "Eumaria Physio customizations"
app_email = "info@kainotomo.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
add_to_apps_screen = [
	{
		"name": "eumaria",
		"logo": "/assets/eumaria/images/eumariaphysio.com.logo_150x150.png",
		"title": "Eumaria",
		"route": "/desk/eumaria"
# 		"has_permission": "eumaria.api.permission.has_app_permission"
	}
]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
app_include_css = "/assets/eumaria/css/eumaria.css"
app_include_js = ["/assets/eumaria/js/filterarea_mobile_fix.js"]

# include js, css files in header of web template
web_include_css = "/assets/eumaria/css/website.css"
# web_include_js = "/assets/eumaria/js/eumaria.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "eumaria/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
doctype_js = {
	"Patient Appointment": ["public/js/patient_appointment.js", "public/js/gift_card_payment.js"],
	"Patient Assessment": "public/js/patient_assessment.js",
}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
doctype_calendar_js = {
	"Patient Appointment": "public/js/patient_appointment_calendar.js"
}

# Website
# ------------------
# mutate the website render context per request (see eumaria/website/context.py)
update_website_context = ["eumaria.website.context.update_website_context"]

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "eumaria/public/icons.svg"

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
# 	"methods": "eumaria.utils.jinja_methods",
# 	"filters": "eumaria.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "eumaria.install.before_install"
after_install = "eumaria.physiotherapy.custom_fields.execute"
after_migrate = [
	"eumaria.physiotherapy.custom_fields.execute",
	"eumaria.overrides.appointment_reminder_override.ensure_scheduler_uses_eumaria_reminder",
]

# Uninstallation
# ------------

# before_uninstall = "eumaria.uninstall.before_uninstall"
# after_uninstall = "eumaria.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "eumaria.utils.before_app_install"
# after_app_install = "eumaria.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "eumaria.utils.before_app_uninstall"
# after_app_uninstall = "eumaria.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "eumaria.notifications.get_notification_config"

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

override_doctype_class = {
	"Patient Appointment": "eumaria.overrides.patient_appointment.PatientAppointment",
}

# Document Events
# ---------------
# Hook on document methods and events

doc_events = {
	"Patient Appointment": {
		"validate": ["eumaria.events.patient_appointment.mark_group_session_reminded"],
		"on_trash": ["eumaria.events.patient_appointment.record_group_session_cancellation"],
		"after_insert": ["eumaria.events.patient_appointment.clear_group_session_cancellation"],
	},
	"Sales Invoice": {
		"on_cancel": "eumaria.overrides.invoice_creation.on_sales_invoice_cancel",
	},
}

# Scheduled Tasks
# ---------------

scheduler_events = {
	"cron": {
		"0 0 * * 4": ["eumaria.events.patient_appointment.clone_group_session_appointments"],
	}
}

# Testing
# -------

# before_tests = "eumaria.install.before_tests"

# Overriding Methods
# ------------------------------
#
override_whitelisted_methods = {
	"healthcare.healthcare.doctype.patient_appointment.patient_appointment.invoice_appointment": "eumaria.overrides.invoice_creation.invoice_appointment",
	"healthcare.healthcare.doctype.patient_appointment.patient_appointment.cancel_appointment": "eumaria.overrides.invoice_creation.cancel_appointment",
}

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["eumaria.utils.before_request"]
# after_request = ["eumaria.utils.after_request"]

# Job Events
# ----------
# before_job = ["eumaria.utils.before_job"]
# after_job = ["eumaria.utils.after_job"]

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
# 	"eumaria.auth.validate"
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

