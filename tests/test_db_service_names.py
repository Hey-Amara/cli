import unittest

import heyamara_cli.commands.db as db_module


class DbServiceNameTests(unittest.TestCase):
    def test_production_profile_uses_the_profile_service_database(self):
        self.assertEqual(db_module._pick_service("profile", "production"), "profile_production")

    def test_staging_profile_uses_the_staging_profile_database(self):
        self.assertEqual(db_module._pick_service("profile", "staging"), "profile_staging")

    def test_production_ats_still_uses_the_shared_database(self):
        self.assertEqual(db_module._pick_service("ats", "production"), "heyamara_prod")


if __name__ == "__main__":
    unittest.main()
