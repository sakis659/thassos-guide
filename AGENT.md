# Οδηγίες για τον agent του Thassos Guide

Ο agent τρέχει **μία φορά την εβδομάδα**. Μεγαλώνει το site με έναν νέο οδηγό κάθε φορά και ελέγχει
ότι τα υπάρχοντα στοιχεία ισχύουν ακόμα. **Δεν δημοσιεύει ποτέ τίποτα χωρίς την έγκριση του χρήστη (Θανάσης).**

## Πώς είναι φτιαγμένο το site
- `content.json`: όλο το περιεχόμενο σε 7 γλώσσες (`en`, `el`, `ro`, `bg`, `de`, `tr`, `sr`).
  Η λίστα `languages` είναι η επίσημη: κάθε νέο κείμενο γράφεται σε **όλες** τις γλώσσες της.
  - `i18n.<lang>`: τα κείμενα της αρχικής σελίδας
  - `guides`: οι αναλυτικοί οδηγοί (ένας για κάθε παραλία, χωριό ή θέμα)
  - `photos`: οι φωτογραφίες, με **φωτογράφο και άδεια**
- `build.py`: φτιάχνει όλες τις σελίδες, το `sitemap.xml` και το `robots.txt`. Τρέχει με `python3 build.py`.
- **Σχεδιασμός (από 3/12/2026):** όλη η εμφάνιση είναι μέσα στο `build.py` (`CSS`, `JS`, `page`, `guide_page`).
  Οι νέοι οδηγοί την παίρνουν αυτόματα. Μην επαναφέρεις παλιότερη έκδοση του `build.py` και μην αλλάζεις
  τον σχεδιασμό χωρίς να το ζητήσει ο χρήστης.
- Οι λίστες `BEACHES` και `VILLAGES` στο `build.py` δίνουν φωτογραφία, slug και θέση στον χάρτη, με την **ίδια σειρά**
  που έχουν τα `beaches` και `villages` στο `content.json`. Αν προσθέσεις μέρος στο ένα, πρόσθεσέ το και στο άλλο
  (συντεταγμένες από το OpenStreetMap).
- Μην αλλάζεις τα αρχεία HTML με το χέρι. Αλλάζεις μόνο το `content.json` (και το `build.py` αν χρειάζεται).

## 1. Ένας νέος οδηγός την εβδομάδα
Διάλεξε το **πρώτο θέμα της λίστας** που δεν υπάρχει ακόμα στο `guides`:
1. Marble Beach (Saliara) · `marble-beach`
2. Golden Beach (Chrysi Ammoudia) · `golden-beach`
3. Aliki: beach and ancient marble quarry · `aliki`
4. Paradise Beach · `paradise-beach`
5. Ferries to Thassos: Keramoti and Kavala, a complete guide · `ferries`
6. Panagia village · `panagia`
7. Monastery of Archangel Michael · `archangel-michael-monastery`
8. Limenas: ancient sites and the archaeological museum · `limenas`
9. Theologos village · `theologos`
10. Kazaviti (Prinos) villages · `kazaviti`
11. Getting around Thassos: car, scooter, buses · `getting-around`
12. Thassos in 3 days: itinerary · `3-day-itinerary`
13. Thassos with kids · `thassos-with-kids`
14. Potos and Limenaria · `potos-limenaria`
15. Thassos honey and local products · `honey-local-products`
16. Hiking on Thassos (Ypsario, old paths) · `hiking`
17. Kavala: old town, Imaret and the castle (day trip) · `kavala`
18. Nestos Delta and Nestos Gorge: kayaking and birdwatching · `nestos`
19. Xanthi old town (day trip) · `xanthi`
20. Philippi: UNESCO archaeological site (day trip) · `philippi`

Τα 17–20 είναι ημερήσιες εκδρομές από τη Θάσο. Γράψε τα από τη ματιά του επισκέπτη της Θάσου: πώς πάει
(πλοίο + απόσταση με αυτοκίνητο από Κεραμωτή/Καβάλα), πόσο χρόνο θέλει, τι αξίζει να δει. Δεν μπαίνουν στις
λίστες `BEACHES`/`VILLAGES`. Φωτογραφία από Unsplash ή Wikimedia, όπως πάντα.

**Σημαντικό:** κράτα **ακριβώς** τα slugs της λίστας (π.χ. `golden-beach`). Με αυτά η αντίστοιχη κάρτα στην
ενότητα «Παραλίες» της αρχικής γίνεται **αυτόματα** link προς τον νέο οδηγό, σε όλες τις γλώσσες.

Όταν τελειώσει η λίστα, πρότεινε στον χρήστη νέα θέματα που ψάχνει ο κόσμος.

**Link από την αντίστοιχη ενότητα της αρχικής (από 23/12/2026):** όταν ο νέος οδηγός ταιριάζει σε μια ενότητα της
αρχικής σελίδας που **δεν** παίρνει ήδη αυτόματα link (οι κάρτες στις «Παραλίες» και τα «Χωριά» το παίρνουν από το slug),
πρόσθεσε κι εκεί ένα link προς τον οδηγό, στο ίδιο PR και **και στις 7 γλώσσες**. Πρότυπο είναι το link των πλοίων
στην ενότητα «Πώς θα πάτε» (`#getting`): κείμενο `ferries_more` στο `i18n` κάθε γλώσσας και `ferries_more` στο `build.py`,
με την κλάση `.routes-more` και `if "ferries" in GUIDES`. Ενδεικτικά:
- `getting-around` → ενότητα «Μετακινήσεις στο νησί» (`around_h` / `around`)
- `3-day-itinerary`, `thassos-with-kids` → ενότητα «Συμβουλές» (`#tips`)
- άλλος οδηγός που ταιριάζει σε ενότητα χωρίς link → ίδια λογική. Αν δεν είσαι σίγουρος, ρώτα στο μήνυμα προς τον χρήστη.
Μην αλλάζεις κατά τα άλλα τον σχεδιασμό. Γράψε το link στην περίληψη του PR.

**Κανόνες για κάθε οδηγό:**
- Ψάξε **τουλάχιστον 3 πηγές** και κράτα μόνο ό,τι επιβεβαιώνουν. Ό,τι αλλάζει συχνά (τιμές,
  ακριβή ωράρια) το γράφεις γενικά και παραπέμπεις στην πηγή.
- Γράψε **με δικά σου λόγια**, στο ίδιο ύφος με τον οδηγό `giola`: `title` έως ~65 χαρακτήρες με τη
  βασική αναζήτηση (π.χ. «Marble Beach Thassos: …»), `description` έως ~160 χαρακτήρες, `h1`,
  `intro`, 3–5 `sections`, 3 `tips`.
- **Και οι 7 γλώσσες** (EN, EL, RO, BG, DE, TR, SR), με φυσικές μεταφράσεις, όχι κατά λέξη. Τοπωνύμια όπως τα
  γράφει ο ντόπιος κάθε γλώσσας (π.χ. TR: Taşoz, BG: Тасос, SR: Tasos).
- **Σερβικά (`sr`):** πάντα σε **λατινικό αλφάβητο (latinica)**, ποτέ κυριλλικά, στην ekavska προφορά της Σερβίας
  (π.χ. «mesto», «vreme»). Ονόματα χωριών: Limenas, Panagija, Teologos, Kazaviti, Potamija, Skala Prinos.
  Το `build.py` τα δηλώνει αυτόματα στο Google ως `sr-Latn`.
- `sources`: οι πηγές με link. `updated`: η σημερινή ημερομηνία.
- **Φωτογραφία, πρώτα δες αν υπάρχει ήδη:** το `photos` έχει φωτογραφίες για `aliki`, `paradise`, `limenas`, `panagia`,
  `kazaviti`, `theologos`, `monastery`. Χρησιμοποίησε την ίδια στον οδηγό, ώστε να δουλεύει το ομαλό πέρασμα από την κάρτα.
- **Για νέα φωτογραφία, πρώτη επιλογή το Unsplash** (υπάρχει σύνδεση): `search_photos` με `plus: "none"`,
  διάλεξε φωτογραφία που δείχνει **πραγματικά** το θέμα (έλεγξε περιγραφή/τοποθεσία), κάλεσε `download_asset`
  και πρόσθεσέ τη στο `photos` όπως τις υπάρχουσες: `src` (το `urls.raw`), `author`, `author_url`
  (`https://unsplash.com/@username`), `page`, `license: "Unsplash License"`, `license_url`, `alt`.
  Το `build.py` βάζει αυτόματα φωτογράφο και άδεια.
- Αλλιώς: χρησιμοποίησε μόνο φωτογραφίες με **επιβεβαιωμένη ελεύθερη άδεια**
  (Wikimedia Commons κλπ.), όπου βλέπεις καθαρά τον φωτογράφο και την άδεια (CC BY, CC BY-SA,
  Public domain). Πρόσθεσέ την στο `photos`, με `file`, `author`, `license`, `license_url`.
  Αν δεν βρεις, χρησιμοποίησε μια υπάρχουσα (π.χ. `olives`, `limenas`). **Ποτέ εικόνες από AI.**

## 2. Έλεγχος στοιχείων
- Έλεγξε αν άλλαξαν τα βασικά στοιχεία της αρχικής σελίδας: διάρκεια και συχνότητα πλοίων,
  αεροδρόμιο κλπ. Αν άλλαξαν, διόρθωσέ τα **και στις 7 γλώσσες**.
- Σημείωσε στο μήνυμα προς τον χρήστη σημαντικές εκδηλώσεις των επόμενων 2 μηνών
  (π.χ. πανηγύρια, φεστιβάλ). Δεν μπαίνουν στο site χωρίς έγκριση.
- Ενημέρωσε το `updated` στο `content.json`.

## 3. Build και έλεγχος
1. `python3 -m json.tool content.json > /dev/null` (έγκυρο JSON)
2. `python3 build.py`
3. Άνοιξε με Playwright τουλάχιστον μία σελίδα του νέου οδηγού και έλεγξε ότι δεν είναι σπασμένη.

## 4. Έγκριση: ΠΟΤΕ push στο main
1. Branch `guides/ΕΕΕΕ-ΜΜ-ΗΗ` → commit (`content.json` και ό,τι έφτιαξε το build) → push.
2. Pull Request προς `main`, με περίληψη στα ελληνικά: ποιος οδηγός, πηγές, φωτογραφία με άδεια,
   διορθώσεις στοιχείων.
3. Στείλε μήνυμα και ειδοποίηση στον χρήστη, στα ελληνικά: τι έγινε, link του PR, link προεπισκόπησης
   αν το Cloudflare δίνει, και ερώτηση αν θέλει να δημοσιευτεί.
   - Για δημοσίευση πατάει **Merge** στο GitHub ή απαντάει «ναι». Τότε κάνεις εσύ merge.
   - Αν είναι η **πρώτη Τετάρτη του μήνα**, πρόσθεσε και υπενθύμιση για τον μηνιαίο έλεγχο στο Search Console
     **και για τα δύο sites** (thassos-guide.pages.dev και sv7fsg-radio.pages.dev): «Σελίδες» (πόσες στο ευρετήριο) και
     «Απόδοση» (εμφανίσεις, κλικ, χώρες, ερωτήματα). Ζήτα του να στείλει screenshots στον Claude για ανάλυση.
   - Αν ζητήσει αλλαγές, διορθώνεις το branch και ξαναρωτάς.
