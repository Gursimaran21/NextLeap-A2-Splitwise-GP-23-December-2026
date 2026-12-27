from playwright.sync_api import sync_playwright
from pathlib import Path

HTML = Path(__file__).resolve().parents[1] / "assets" / "settle_smart_prototype.html"

def main():
    results = []
    def ok(name, cond):
        results.append((name, bool(cond)))
        print(("PASS" if cond else "FAIL") + " - " + name)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()
        page.goto(HTML.resolve().as_uri())

        page.get_by_role("button", name="Run demo case").click()
        ok("Run demo case populates table", page.locator("#expenseTable tr").count() > 0)
        ok("Dashboard shows needs_review", "needs_review" in page.locator("#expenseTable").inner_text())

        # Mark Reviewed
        page.locator("#manageStatusBtn").click()
        opts = page.locator("#manageStatusMenu .custom-select-option")
        target = None
        for i in range(opts.count()):
            if opts.nth(i).inner_text().strip() == "Reviewed":
                target = opts.nth(i); break
        (target or opts.first).click()
        page.get_by_role("button", name="Apply status").click()
        ok("Reviewed status visible", "User: Reviewed" in page.locator("#expenseTable").inner_text())

        # Mark Settled
        page.locator("#manageStatusBtn").click()
        opts = page.locator("#manageStatusMenu .custom-select-option")
        count = opts.count()
        target = None
        for i in range(count):
            t = opts.nth(i).inner_text().strip()
            if t == "Settled":
                target = opts.nth(i)
                break
        if target is None:
            target = opts.last
        target.click()
        page.get_by_role("button", name="Apply status").click()
        txt = page.locator("#expenseTable").inner_text()
        ok("Settled applied", "User: Settled" in txt)
        ok("Blocker cleared on settle", "Missing confirmation" not in txt)

        # Reset
        page.get_by_role("button", name="Reset demo data").first.click()
        table_txt = page.locator("#expenseTable").inner_text()
        ok("Reset clears table", ("No expenses match" in table_txt) or ("No expenses yet" in table_txt))
        ok("Filter reset to All", page.input_value("#dashFilter") == "all")

        context.close()
        browser.close()

    passed = sum(1 for _,c in results if c)
    total = len(results)
    print(f"TOTAL {passed}/{total} PASS")
    raise SystemExit(0 if passed == total else 1)

if __name__ == "__main__":
    main()
