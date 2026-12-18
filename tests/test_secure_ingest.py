import unittest

from examples.secure_ingest import validate_payload


class SecureIngestTests(unittest.TestCase):
    def test_accepts_sanitized_content(self):
        document = validate_payload({
            "title": "Demo",
            "content": "A public architecture description.",
            "source_type": "test",
        })
        self.assertEqual(document.title, "Demo")
        self.assertEqual(len(document.fingerprint), 64)

    def test_rejects_sensitive_field(self):
        with self.assertRaisesRegex(ValueError, "Sensitive fields"):
            validate_payload({
                "title": "Unsafe",
                "content": "Example",
                "api_key": "not-a-real-key",
            })

    def test_rejects_secret_like_content(self):
        with self.assertRaisesRegex(ValueError, "appears to contain a secret"):
            validate_payload({
                "title": "Unsafe",
                "content": "secret = do-not-publish",
            })

    def test_fingerprint_ignores_whitespace_but_respects_source(self):
        first = validate_payload({"title": "读书笔记", "content": "索引   与检索"})
        base = {"title": "读书笔记", "content": "索引 与检索"}
        self.assertEqual(first, validate_payload(base))
        self.assertNotEqual(first.fingerprint, validate_payload({**base, "source_type": "book"}).fingerprint)

    def test_rejects_invalid_text_in_every_field(self):
        for field, limit in (("title", 200), ("content", 20_000), ("source_type", 40)):
            for bad in (None, {}, [], "  ", "a" * (limit + 1), "secret = example"):
                with self.subTest(field=field, kind=type(bad).__name__), self.assertRaises(ValueError):
                    validate_payload({"title": "Demo", "content": "Example", field: bad})

    def test_rejects_mixed_case_and_hyphenated_keys(self):
        for key in (" Api-Key ", "Private-Key", " TOKEN "):
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, "Sensitive fields"):
                validate_payload({"title": "Demo", "content": "Example", key: "placeholder"})


if __name__ == "__main__":
    unittest.main()
