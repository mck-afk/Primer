def test_journal_entry(page):
    page.goto("http://localhost:5050/", wait_until="domcontentloaded")

    page.wait_for_selector("#colour")

    page.select_option("#colour", "Red")
    page.select_option("#sleep", "Z")
    page.fill("#consistency", "Daily walk")
    page.fill("#productivity", "Finished project")
    page.fill("#anticipatory", "Looking forward to tomorrow")
    page.click("button[type=submit]")

    page.goto("http://localhost:5050/summary", wait_until="domcontentloaded")

    assert "Red" in page.content()