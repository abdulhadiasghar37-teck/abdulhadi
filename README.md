# Abdul Hadi Portfolio

The portfolio now runs as a Django application. Its page is rendered with HTML
templates, styled with plain CSS, and uses a small amount of JavaScript for the
mobile menu, project details, and scroll effects. Contact form submissions are
validated by Django and saved to the configured database.

## Run locally

1. Install Python 3.12 and the project dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

2. Create the local database:

   ```powershell
   python manage.py migrate
   ```

3. Start the development server:

   ```powershell
   python manage.py runserver
   ```

4. Open <http://127.0.0.1:8000/>.

To review contact form submissions, create an admin login with
`python manage.py createsuperuser`, then visit <http://127.0.0.1:8000/admin/>.
Use the **Projects** section in the admin panel to add portfolio cards. Enter
technology tags as a comma-separated list, add an optional project link, and
adjust the display order as needed. Upload an optional preview image, GIF, or
video (JPG, PNG, GIF, WebP, MP4, or WebM) to display it in the project card.
Choose **Live** and add a project link to make any project's preview open that
link. Choose **Draft** to open a gallery popup instead. Add gallery images in
the project's **Gallery images** section in the admin panel.

## Deploy to Vercel

Import this repository with the Django framework preset and use the repository
root as the project root. Leave the Build Command and Output Directory at their
defaults. Vercel runs the migration hook in `pyproject.toml` and collects
`/static/` assets, including the Django admin assets, for its CDN.
Keep the dependencies in `pyproject.toml` (Vercel) and `requirements.txt`
(local pip installs) in sync.

Set these environment variables for each Vercel environment you deploy to.

| Variable | Value |
| --- | --- |
| `DATABASE_URL` | Neon pooled PostgreSQL connection string, including its SSL parameters |
| `DATABASE_URL_UNPOOLED` | Direct connection string for the same Neon database and branch |
| `DJANGO_SECRET_KEY` | A unique, randomly generated Django secret |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated custom hostnames, without schemes |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | Comma-separated HTTPS origins that are allowed to submit requests |

Keep Vercel's system environment variables enabled so Django can allow the
generated deployment and branch domains automatically. Point Preview's Neon
URLs to a separate branch so preview builds run migrations in isolation.
The app uses the pooled URL at runtime, and the build hook selects the direct
URL for migrations. With both database URLs unset and Vercel disabled, Django
uses the local `db.sqlite3` file.

Local admin uploads are stored under `media/` and served at `/media/`. Vercel
collects the repository's committed media alongside static assets and serves it
at `/static/media/` on its CDN. Keep each file's path relative to `media/`
the same as the path stored in the database. For example, a project preview
stored as `projects/previews/image.png` is served at
`/static/media/projects/previews/image.png`.

The admin displays existing media fields as read-only on Vercel. To add or
replace media, upload it locally, commit the files under `media/`, and
redeploy. Set up the corresponding database records with paths relative to
`media/`, as in the data transfer below.

Schema migrations create tables. If your existing projects, skills, or contact
messages are stored in a local SQLite database, export those rows with
`python manage.py dumpdata portfolio --output portfolio-data.json` while using
SQLite. Load the fixture into an empty, migrated Neon database with
`python manage.py loaddata portfolio-data.json` from an environment where
`DATABASE_URL` points to that database. Keep the fixture private because it may
contain contact messages. Create a production admin using
`python manage.py createsuperuser` against the same database.
