✈️ Flight Search API (FastAPI + Playwright)

This backend API automates a real browser using Playwright to scrape flight information from BudgetTicket.in.
It takes origin and destination as input, performs the search, and returns live flight data as JSON.

🚀 Features

Scrapes real-time flight results

Uses Playwright (real Chromium browser)

Built with FastAPI

Accepts dynamic origin & destination

Returns structured JSON output

Can be connected to any frontend or mobile app

📡 API Endpoint
GET /search-flights
Query Parameters:
Name	Type	Default	Description
origin	string	Guwhati	Origin city
destination	string	Delhi	Destination city
Example:
/search-flights?origin=Guwhati&destination=Delhi

📦 Installation & Setup
1️⃣ Clone the repository
git clone https://github.com/GhantaPrathyusha/flight-backend.git
cd flight-backend

2️⃣ Create virtual environment
python -m venv venv


Activate it:

Windows:

venv\Scripts\activate


Mac/Linux:

source venv/bin/activate

3️⃣ Install dependencies
pip install -r requirements.txt
playwright install chromium

▶️ Running the API locally

Start the FastAPI server:

uvicorn main:app --reload


API will run at:

👉 http://127.0.0.1:8000

Interactive API docs:

👉 http://127.0.0.1:8000/docs

🧪 Example JSON Output
{
  "total_flights": 3,
  "flights": [
    {
      "airline": "IndiGo",
      "flight_number": "6E 247",
      "departure": "07:55",
      "arrival": "10:20",
      "price": "₹5,999",
      "origin": "Guwhati",
      "destination": "Delhi",
      "searchdatetime": "2024-02-20T14:15:00Z"
    }
  ]
}

🌐 Deployment Guide (Render Recommended)
1. Add a requirements.txt file:
fastapi
uvicorn
playwright

2. Production Start Command:
uvicorn main:app --host 0.0.0.0 --port 10000

3. Install Playwright browser on server:
playwright install chromium

Works on hosting platforms:

Render.com ✔

Railway.app ✔

DigitalOcean (Droplet) ✔
❌ Vercel (backend not supported)
❌ Netlify (backend not supported)

📂 Project File Structure
flight-backend/
│── main.py
│── requirements.txt
│── README.md
│── .gitignore

🔗 Frontend for this API

Frontend repo:
👉 https://github.com/YOUR_USERNAME/flight-frontend

(or add when ready)

📝 Notes

The API may take 6–12 seconds because it loads a real browser.

Avoid calling the API too fast to prevent blocking from the target website.

Use headless mode for faster scraping if UI is not needed.
