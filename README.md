# Delhi High Court Case Data Fetcher

This is a **Flask-based web application** that fetches case metadata and the latest judgment/order PDFs from the [Delhi High Court website](https://delhihighcourt.nic.in/case.asp) using browser automation with Selenium.

> Built for internship evaluation to demonstrate real-world scraping, backend dev, and automation skills.

---

## Features

- Search by Case Type, Case Number, and Filing Year
- Displays:
  - Parties Involved
  - Filing Date
  - Next Hearing Date
  - Most Recent Order/Judgment PDF Link
- Logs queries to a local SQLite database with timestamp and raw HTML
- CAPTCHA support via **manual entry**
- Clean Flask backend with Bootstrap frontend

---

## Purpose

Developed as part of an **internship assignment** to:

- Build a real-world court data fetcher tool
- Work with public legal portals and CAPTCHA challenges
- Demonstrate backend dev, scraping, database, and Flask integration

---

## Tech Stack

| Technology | Role                      |
| ---------- | ------------------------- |
| Python     | Core Programming          |
| Flask      | Web Framework             |
| Selenium   | Web Automation / Scraping |
| SQLite     | Local DB for logging      |
| Bootstrap  | Frontend Styling          |
| Jinja2     | Templating Engine         |

---

