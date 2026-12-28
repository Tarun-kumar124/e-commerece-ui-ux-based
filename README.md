# Flask Mini Store

A beginner-friendly Flask e-commerce-style demo with Home, About, Products, Contact and Cart pages.

## Run locally
1. Install Python 3.10 or newer.
2. Create and activate a virtual environment:
   - Windows: `py -m venv venv` then `venv\\Scripts\\activate`
   - macOS/Linux: `python3 -m venv venv` then `source venv/bin/activate`
3. Install dependencies: `pip install -r requirements.txt`
4. Run: `python app.py`
5. Open `http://127.0.0.1:5000`.

## Deploy on Render
Create a Render **Web Service** connected to this GitHub repository.
- Build Command: `pip install -r requirements.txt`
- Start Command: `gunicorn app:app`
- Runtime: Python 3

Add an environment variable named `SECRET_KEY` with a long random value in Render before deploying.

## Demo limitations
This is a learning project, not a production-ready store. Cart data is stored in the browser session. Contact messages are only acknowledged on screen; they are not emailed or saved. No checkout or payment gateway is connected.

For production, add a database, CSRF protection, secure configuration, validation, order management, authentication and a payment provider. Do not use Flask debug mode in production.
