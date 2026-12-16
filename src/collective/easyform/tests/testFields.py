from bs4 import BeautifulSoup
from collective.easyform.api import set_fields
from collective.easyform.tests import base
from plone import schema
from plone.app.testing import SITE_OWNER_NAME
from plone.app.testing import SITE_OWNER_PASSWORD
from plone.supermodel import model
from plone.testing.zope import Browser

import transaction


class IFormFields(model.Schema):
    required_field = schema.TextLine(title="Required Field", required=True)
    optional_field = schema.TextLine(title="Optional Field", required=False)


class FieldsListingFunctionalTestCase(base.EasyFormFunctionalTestCase):
    def setUp(self):
        base.EasyFormFunctionalTestCase.setUp(self)
        self.portal = self.layer["portal"]
        self.portal_url = self.portal.absolute_url()
        self.browser = Browser(self.layer["app"])
        self.browser.handleErrors = False
        self.browser.addHeader(
            "Authorization", "Basic " + SITE_OWNER_NAME + ":" + SITE_OWNER_PASSWORD
        )
        set_fields(self.ff1, IFormFields)
        transaction.commit()

    def test_fields_listing_required_indicator_without_html5_required(self):
        self.browser.open(self.portal_url + "/test-folder/ff1/fields")
        soup = BeautifulSoup(self.browser.contents, "html.parser")

        required_input = soup.find("input", {"name": "form.widgets.required_field"})
        self.assertIsNotNone(required_input)
        self.assertNotIn("required", required_input.attrs)
        self.assertIn("required", required_input.get("class", []))

        optional_input = soup.find("input", {"name": "form.widgets.optional_field"})
        self.assertIsNotNone(optional_input)
        self.assertNotIn("required", optional_input.attrs)
        self.assertNotIn("required", optional_input.get("class", []))
