# Splash Waterpark Website 🌊

**Complete Python Flask app with DB transactions, live features, modern UI.**

## Quick Start (Windows)
```
cd C:/Users/BAPS/Desktop/waterpark_website
pip install -r requirements.txt
python app.py
```
**Open:** http://127.0.0.1:5000

## Features
- **Live Crowd**: Auto-refresh % per ride
- **Interactive Map**: Click zones
- **Security**: Info/locations
- **Tickets**: Online booking + SMS sim
- **Transactions DB**: View all bookings at /transactions (`waterpark.db`)
- **Emergency**: Quick calls
- **Attractive**: Particles, slider, animations, responsive

## Database
SQLite `waterpark.db` auto-created. Stores bookings (ID, time, adults/children, mobile, total).

**Test Flow:** Tickets → Book → Transactions table updates!

**All libraries included.**
