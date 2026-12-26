# Copyright (c) 2026, KAINOTOMO PH LTD and contributors
# For license information, please see license.txt

from frappe.model.document import Document


class GroupSessionCancellation(Document):
	"""A group-session slot (patient + appointment type + date + time) that the
	weekly group-session carry-over must never recreate (issue #71).

	Rows are created by the ``on_trash`` hook of Patient Appointment and removed
	by its ``after_insert`` hook when the patient is booked for that slot again.
	"""

	def validate(self):
		if not self.appointment_time:
			self.appointment_time = "00:00:00"
