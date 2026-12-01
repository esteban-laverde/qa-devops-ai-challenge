import re

from playwright.sync_api import expect

from pages.base_page import BasePage


class CartPage(BasePage):
    def go_to_cart(self):
        self.page.locator("#cartur").click()
        self.page.wait_for_load_state("domcontentloaded")
        self.page.wait_for_selector("#tbodyid", state="attached", timeout=15000)
        self.page.wait_for_timeout(1200)

    def get_product_names(self):
        self.page.wait_for_selector("#tbodyid", state="attached", timeout=15000)
        self.page.wait_for_timeout(1200)
        names = self.page.locator("#tbodyid tr td:nth-child(2)").all_inner_texts()
        return [name.strip() for name in names if name.strip()]

    def should_contain_products(self, first_product: str, second_product: str):
        expected = (first_product, second_product)
        max_attempts = 3

        # Consultar de nuevo el carrito si una lectura asincrona queda incompleta.
        # No volver a agregar productos: podria duplicar una compra.
        for attempt in range(1, max_attempts + 1):
            try:
                names = self.page.locator("#tbodyid tr td:nth-child(2)")
                for product in expected:
                    expect(names.filter(has_text=re.compile(r"^\s*" + re.escape(product) + r"\s*$"))).to_be_visible(timeout=10000)
                print(f"Carrito validado en consulta {attempt}: {expected}")
                return
            except AssertionError as exc:
                actual = self.page.locator("#tbodyid tr td:nth-child(2)").all_inner_texts()
                print(f"Consulta {attempt}/{max_attempts}: esperados={expected}; encontrados={actual}")
                if attempt == max_attempts:
                    raise AssertionError(
                        f"Carrito incompleto tras {max_attempts} consultas. "
                        f"Esperados: {expected}. Encontrados: {actual}."
                    ) from exc
                self.page.reload(wait_until="domcontentloaded", timeout=30000)
                self.page.wait_for_selector("#tbodyid", state="attached", timeout=15000)

    def delete_all_products(self):
        self.go_to_cart()
        while self.page.locator("a", has_text="Delete").count() > 0:
            rows_before = self.page.locator("#tbodyid tr").count()
            self.page.locator("a", has_text="Delete").first.click()
            self.page.wait_for_function(
                "(rowsBefore) => document.querySelectorAll('#tbodyid tr').length < rowsBefore",
                arg=rows_before,
                timeout=15000,
            )
            self.page.wait_for_timeout(1000)

    def should_be_empty(self):
        self.page.wait_for_selector("#tbodyid", state="attached", timeout=15000)
        expect(self.page.locator("#tbodyid tr")).to_have_count(0, timeout=15000)
