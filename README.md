# 🎵 Django Music Library API

A small Django REST API for managing artists, albums, songs, and user playlists.
This project was built as a **practice exercise** to refresh Django skills (models, ORM, authentication, DRF, filtering, annotations).

---

## Features

* User registration & JWT authentication (via `djangorestframework-simplejwt`)
* CRUD endpoints for **Artists, Albums, Songs, Playlists**
* Many-to-Many relationships (songs ↔ artists, playlists ↔ songs)
* Query filtering (e.g. `?min_duration=300`) with `django-filter`
* ORM aggregation (`annotate` song counts in playlists)
* Generic APIViews vs hand-rolled APIViews (side-by-side)

---

## Tech Stack

* **Python 3.12**
* **Django 5.2.5**
* **Django REST Framework 3.16.1**
* **django-filter 25.1**
* **djangorestframework-simplejwt 5.5.1**

---

## Installation

```bash
git clone https://github.com/AliAfkhamii/django-music-library.git
cd django-music-library
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

---

## Authentication

* **Register:** `POST /api/v1/register/`
* **Login:** `POST /api/v1/login/` → returns JWT access/refresh tokens
* Add header to requests:

  ```
  Authorization: Bearer <your-token>
  ```

---

## Example Endpoints

### Artists

* `GET /api/v1/artists/` → list artists
* `POST /api/v1/artists/` → create artist
* `GET /api/v1/artists/<id>/` → retrieve artist with albums

### Albums

* `POST /api/v1/albums/` → create album
* `GET /api/v1/albums/<id>/` → retrieve album with songs and artists

### Songs

* `GET /api/v1/songs/?min_duration=300` → list songs longer than 5min
* `POST /api/v1/songs/` → create new song

### Playlists

* `GET /api/v1/playlists/` → list user’s playlists
* `POST /api/v1/playlists/` → create playlist and add songs
* `GET /api/v1/albums/with_song_counts/` → list albums with song counts

---

## Notes

* This project is a **learning exercise / toy app**. It’s not meant for production.
* Shows off Django patterns:

  * Generic views vs custom APIViews
  * Auth-protected endpoints
  * ORM filtering, annotations, relationships
