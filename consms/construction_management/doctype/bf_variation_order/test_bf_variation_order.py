from unittest.mock import patch

import frappe
from frappe.tests import UnitTestCase

from consms.construction_management.variations import boq_item_query, get_boq_item


class TestBFVariationOrder(UnitTestCase):
	def test_lookup_checks_parent_permission(self):
		with patch("frappe.get_doc") as get_doc, patch("frappe.db.get_value") as get_value:
			get_doc.return_value.check_permission.side_effect = frappe.PermissionError
			with self.assertRaises(frappe.PermissionError):
				get_boq_item("BOQ-1", "line-1")
			get_value.assert_not_called()

	def test_lookup_rejects_foreign_line(self):
		with patch("frappe.get_doc"), patch("frappe.db.get_value", return_value=None) as get_value:
			with self.assertRaises(frappe.ValidationError):
				get_boq_item("BOQ-1", "foreign-line")
			self.assertEqual(get_value.call_args.args[1]["parent"], "BOQ-1")

	def test_search_requires_parent_permission(self):
		with patch("frappe.get_doc") as get_doc, patch("frappe.get_all") as get_all:
			get_doc.return_value.check_permission.side_effect = frappe.PermissionError
			with self.assertRaises(frappe.PermissionError):
				boq_item_query("BF BOQ Item", "", "name", 0, 10, {"parent": "BOQ-1"})
			get_all.assert_not_called()
