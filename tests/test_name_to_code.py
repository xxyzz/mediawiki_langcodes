from unittest import TestCase

from mediawiki_langcodes import name_to_code


class TestNameToCode(TestCase):
    def test_only_code_name(self) -> None:
        self.assertEqual(name_to_code("English"), "en")

    def test_in_lang(self) -> None:
        self.assertEqual(name_to_code("English", "en"), "en")

    def test_zh_extra(self) -> None:
        self.assertEqual(name_to_code("韓語"), "ko")

    def test_non_ascii_lower_case(self) -> None:
        self.assertEqual(name_to_code("Английский", "ru"), "en")

    def test_de_lang_code(self) -> None:
        self.assertEqual(name_to_code("Deutsch"), "de")

    def test_pl_edition_data(self) -> None:
        self.assertEqual(name_to_code("język chiński standardowy", "pl"), "zh")
        self.assertEqual(name_to_code("chiński standardowy", "pl"), "zh")

    def test_es_edition_data(self) -> None:
        self.assertEqual(name_to_code("afar", "es"), "aa")

    def test_nrf_nrm(self) -> None:
        self.assertEqual(name_to_code("Norman", "en"), "nrf")
        self.assertEqual(name_to_code("Narom", "en"), "nrm")

    def test_vi_codes(self) -> None:
        self.assertEqual(name_to_code("Đa ngữ", "vi"), "mul")
        self.assertEqual(name_to_code("Tiếng Tày", "vi"), "tyz")

    def test_th_heading_prefix(self) -> None:
        self.assertEqual(name_to_code("ภาษาไทย", "th"), "th")

    def test_grc_pl(self) -> None:
        self.assertEqual(name_to_code("język starogrecki", "pl"), "grc")

    def test_ru_tly(self) -> None:
        # from mediawiki-extensions-cldr
        self.assertEqual(name_to_code("Талышский", "ru"), "tly")

    def test_no_en_wiktionary_other_names(self) -> None:
        self.assertEqual(name_to_code("Bima", "en"), "bhp")
