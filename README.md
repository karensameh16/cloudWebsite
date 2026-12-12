# cloudWebsite
# Student Activities Club Website

A small website for the Student Activities Club (CS433 Case Study 4).

## Pages
- Home
- Events
- Contact (form that saves messages)

## Contact form rules
- A valid message is saved in a SQLite database.
- An empty or spaces-only message is refused (HTTP 400).

## How to run

1. Install Python 3.11 or newer.
2. Clone the repo:

```
git clone https://github.com/karensameh16/cloudWebsite.git
cd cloudWebsite/iaas-paas
```

3. Install Flask and run:

```
pip install flask
python app.py
```

4. Open http://127.0.0.1:5000 in the browser.

To see saved messages: http://127.0.0.1:5000/messages

## Project structure
- `iaas-paas/app.py` : Flask backend
- `iaas-paas/static/` : HTML pages (index, events, contact)
