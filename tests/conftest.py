# tests/conftest.py
import pytest
import threading
import time
from playwright.sync_api import sync_playwright
from app import create_app  # import the factory

@pytest.fixture(scope="session")
def flask_server():
    app = create_app()
    
    def run():
        app.run(port=5050)

    thread = threading.Thread(target=run)
    thread.daemon = True
    thread.start()

    time.sleep(1)  # wait for server to start
    yield

@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        yield browser
        browser.close()

@pytest.fixture
def page(browser, flask_server):
    page = browser.new_page()
    yield page
    page.close()
