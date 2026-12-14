from bs4 import BeautifulSoup
from collective.easyform.tests import base
from plone.app.testing import SITE_OWNER_NAME
from plone.app.testing import SITE_OWNER_PASSWORD
from plone.testing.zope import Browser

import transaction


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
        transaction.commit()

    def test_fields_listing_does_not_render_html5_required_attribute(self):
        self.browser.open(self.portal_url + "/test-folder/ff1/fields")
        soup = BeautifulSoup(self.browser.contents, "html.parser")
        topic_input = soup.find("input", {"name": "form.widgets.topic"})
        self.assertIsNotNone(topic_input)
        self.assertNotIn("required", topic_input.attrs)
        self.assertIn("required", topic_input.get("class", []))
