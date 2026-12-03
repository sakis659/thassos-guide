# Thassos Guide

Πολύγλωσσος οδηγός για τη Θάσο (EN, EL, RO, BG, DE, TR, SR), φιλοξενείται δωρεάν στο Cloudflare Pages.

- `content.json`: όλα τα κείμενα σε 7 γλώσσες και οι φωτογραφίες (με φωτογράφο και άδεια)
- `AGENT.md`: οδηγίες για τον εβδομαδιαίο agent και για όποια συνομιλία Claude συνεχίζει το site
- `build.py`: όλος ο σχεδιασμός· φτιάχνει τις σελίδες: `/` (αγγλικά), `/el/`, `/ro/`, `/bg/`, `/de/`, `/tr/`, `/sr/`, `sitemap.xml`, `robots.txt`

Για αλλαγές: διορθώνεις το `content.json` και τρέχεις `python3 build.py`.

Χρησιμοποιεί: [Leaflet](https://leafletjs.com) και [OpenStreetMap](https://www.openstreetmap.org/copyright) (χάρτης), [Lucide](https://lucide.dev) (εικονίδια), [MET Norway](https://api.met.no) (καιρός).
