import unittest

from careerforge.adapters import DraftAdapter, prepare_action


class AdapterTests(unittest.TestCase):
    def test_draft_adapter_never_connects_to_an_outside_service(self):
        request = prepare_action(
            DraftAdapter(),
            "send_message",
            {"person": "example"},
            {"text": "Hello"},
        )

        self.assertEqual(request.target["service"], "draft only")
        self.assertEqual(request.status, "needs_approval")

    def test_adapter_keeps_the_exact_payload_for_review(self):
        payload = {"text": "A real draft", "links": ["https://example.com"]}
        request = prepare_action(DraftAdapter(), "publish_post", {}, payload)

        self.assertEqual(request.payload, payload)
