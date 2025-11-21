from fastapi import FastAPI
from fastapi.responses import JSONResponse
from playwright.sync_api import sync_playwright
from datetime import datetime
import time

app = FastAPI(title="Flight Search API", version="1.1")

@app.get("/search-flights")
def search_flights(
    origin: str = "Guwhati",
    destination: str = "Delhi"
):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://www.budgetticket.in", timeout=60000)
        print("✅ Opened BudgetTicket.in")

        # Wait for page to load
        page.wait_for_selector("input[placeholder='Select Origin City']", timeout=20000)

        print("✈️ Entering Origin: Guwhati")
        from_input = page.locator("input[placeholder='Select Origin City']").nth(0)
        from_input.click()
        from_input.fill("Guwhati")
        page.wait_for_timeout(2000)
        #page.keyboard.press("ArrowDown")
        page.keyboard.press("Enter")

        # --- Fill in Destination ---
        print("🏙️ Entering Destination: Delhi")
        to_input = page.locator("input[placeholder='Select Destination City']").nth(0)
        to_input.click()
        to_input.fill("Delhi")
        page.wait_for_timeout(2000)
        page.keyboard.press("ArrowDown")
        page.keyboard.press("Enter")

        # --- Click Search ---
        print("🔍 Clicking Search Flights...")
        page.locator("input[type='submit'][value='Search']").click()

        # --- Wait for results ---
        print("⏳ Waiting for results to load...")
        page.wait_for_load_state("networkidle", timeout=60000)
        time.sleep(6)

        # --- Extract flights ---
        flights = []
        cards = page.query_selector_all("div.col-12.col-md-12:has(img.air-logo-md)")

        print(f"📦 Found {len(cards)} flight entries")

        for card in cards:
            airline = card.query_selector("p.h6.responsive-bold.mb-0.ng-binding")
            flight_number = card.query_selector("p.mb-0.d-inline.d-lg-block.ng-binding")
            departure = card.query_selector("div:nth-child(3) .text-mild-dark.d-block.ng-binding.h4")
            arrival = card.query_selector("div:nth-child(5) .text-mild-dark.d-block.ng-binding.h4")
            price = card.query_selector(".lbl-huge, .lbl-medium")

            flights.append({
                "airline": airline.inner_text().strip() if airline else None,
                "flight_number": flight_number.inner_text().strip() if flight_number else None,
                "departure": departure.inner_text().strip() if departure else None,
                "arrival": arrival.inner_text().strip() if arrival else None,
                "price": price.inner_text().strip() if price else None,
                "origin": origin,
                "destination": destination,
                "searchdatetime": datetime.utcnow().isoformat() + "Z"
            })

        browser.close()

    response = {
        "total_flights": len(flights),
        "flights": flights
    }

    return JSONResponse(content=response)
