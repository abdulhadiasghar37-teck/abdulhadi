# Abdul Hadi Portfolio

The portfolio now runs as a Django application. Its page is rendered with HTML
templates, styled with plain CSS, and uses a small amount of JavaScript for the
mobile menu, project details, and scroll effects. Contact form submissions are
validated by Django and saved to SQLite.

## Run locally

1. Install Python dependencies:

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
In production, configure your web server or media storage to serve uploaded
files from `MEDIA_ROOT` at `MEDIA_URL`.

For deployment, set `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=false`, and
`DJANGO_ALLOWED_HOSTS` to your own values. The included secret fallback is for
local development only.
