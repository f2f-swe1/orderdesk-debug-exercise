# OrderDesk - debugging exercise

A small Django app that shows orders and a revenue summary. Users say some numbers and pages look wrong.
Your job: find out why, fix it, and show how you found it.

**Time:** about 60 minutes for debugging + 20 minutes for `fundamentals/`.
**Experience level:** this is written for 1-2 years of experience. You are not expected to know everything - we care about how you investigate.
Use any tools you normally use, including AI. You will be asked to explain your work, so only submit what you understand.

---

## 1. Set up (about 10 minutes)

You need Python 3.10+ and Git. Check with `python --version` and `git --version`.

**Step 1 - Create your own private copy**
On this GitHub page click **Use this template -> Create a new repository**.
Choose *Private*. Then **Settings -> Collaborators -> Add people** and add the reviewer username we emailed you.
(We must be able to see your commits. Do not make it public.)

**Step 2 - Clone it**

    git clone <your-new-repo-url>
    cd <your-new-repo-folder>

**Step 3 - Create a virtual environment and install**

    python -m venv .venv
    source .venv/bin/activate          # Windows: .venv\Scripts\activate
    pip install -r requirements.txt

**Step 4 - Create the database and load the data**

    python manage.py migrate
    python manage.py ingest_orders data/orders_raw.csv

You should see a line like `read=... loaded=... rejected=...`. Remember it - it matters later.

**Step 5 - Start the app**

    python manage.py runserver

Open http://127.0.0.1:8000/ - you should see Orders and Revenue summary.

**Step 6 - Make your working branch**

    git checkout -b fixes

---

## 2. The tickets

1. "Orders page: the first page looks wrong and the last page is empty."
2. "Revenue summary for 1-10 March does not match what finance calculated from the raw CSV."
3. "Revenue went up after ops ran the load a second time."
4. "Finance says some rows from the raw file never reach the database. Which ones, and why?"

A teammate left a note: *"I am fairly sure the problem is in the dashboard JavaScript."* (Not verified.)

## 3. How to work (please follow this)

1. **Look before you change.** Open the page, press **F12 -> Network tab**, reload. Find the request behind each problem. Look at its URL, status and response.
2. **Write what you see** in `DEBUG_LOG.md` as you go - wrong guesses too.
3. **Prove the cause** before fixing (a curl, a Django shell query, a print, a test).
4. **One commit per ticket**, with a clear message. Keep fixes small - do not rewrite the app.
5. **Prove it is fixed** (before/after evidence). Add a test if you can.
6. For the data tickets, compare the database to the CSV yourself. Do not trust the app's own numbers.

## 4. Where to look (file map)

| File | What it is |
|---|---|
| `templates/dashboard.html` | The page. Plain HTML + `fetch` calls to the API. |
| `orders/urls.py` | Which URL goes to which view. |
| `orders/views.py` | The two API endpoints: `/api/orders/` and `/api/summary/`. |
| `orders/models.py` | `Order` and `OrderLine` tables. |
| `orders/management/commands/ingest_orders.py` | The pipeline: reads the CSV and fills the database. |
| `data/orders_raw.csv` | The raw input. |
| `orderdesk/settings.py` | Django settings (you should not need to change it). |
| `fundamentals/` | Part 2, plain Python, no Django. |
| `DEBUG_LOG.md` | Your investigation notes. Required. |

Useful commands:

    python manage.py shell                          # query the database
    python manage.py test                           # run tests
    curl "http://127.0.0.1:8000/api/orders/?page=1" # call an API directly
    rm db.sqlite3 && python manage.py migrate && python manage.py ingest_orders data/orders_raw.csv   # start the data from scratch

## 5. Part 2 - fundamentals

See `fundamentals/README.md`.

## 6. Submit

    git push -u origin fixes

On GitHub open a **Pull Request from `fixes` into `main` in your own repo** (do not merge it). Make sure `DEBUG_LOG.md` is filled in.
Send us the link to your repo. We will read every commit.
