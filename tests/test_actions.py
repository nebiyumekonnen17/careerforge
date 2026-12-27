import json
import unittest

from careerforge.actions import create_request


class ActionTests(unittest.TestCase):
    def test_new_write_action_needs_approval(self):
        request = create_request("publish_post", {"service": "linkedin"}, {"text": "Hello"})

        self.assertEqual(request.status, "needs_approval")
        self.assertIsNone(request.approved_at)


    def test_approval_is_explicit(self):
        request = create_request("publish_post", {"service": "linkedin"}, {"text": "Hello"})
        request.approve()
        data = json.loads(request.to_json())

        self.assertEqual(data["status"], "approved")
        self.assertIsNotNone(data["approved_at"])
