"""Point d'entrée WSGI pour la mise en ligne.

    gunicorn wsgi:server --bind 0.0.0.0:8050 --workers 2 --timeout 120

Sous un sous-chemin (ex. https://analyse.geoportail.gouv.tg/securite-routiere/), définir avant le lancement :
    DASH_URL_BASE_PATHNAME=/securite-routiere/
ou, derrière un proxy qui retire le préfixe : DASH_REQUESTS_PATHNAME_PREFIX=/securite-routiere/
"""
from app import create_app

app = create_app()
server = app.server
