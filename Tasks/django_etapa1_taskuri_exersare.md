# Curs Django — Set de exerciții practice

> **Durată estimată:** 1 oră și 30 minute
> **Ce vei face:** vei adăuga pagini noi, un footer mai bogat, un meniu reorganizat și o pagină de eroare personalizată într-un proiect Django existent.

---

## Starea de pornire

Acest set de exerciții pornește de la un proiect Django numit `socialnet` care are deja:

- Un mediu virtual configurat (folder `venv/`)
- Django instalat
- O aplicație numită `feed` înregistrată în `INSTALLED_APPS`
- Două pagini funcționale: Acasă (`/`) și Despre (`/despre/`)
- Un fișier `base.html` cu layout comun (header, footer simplu, meniu de navigație)
- Un fișier CSS în `feed/static/feed/style.css`

**Structura folderelor proiectului:**

```
socialnet/
├── venv/
├── socialnet/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── feed/
│   ├── __init__.py
│   ├── views.py
│   ├── urls.py
│   ├── static/
│   │   └── feed/
│   │       └── style.css
│   └── templates/
│       └── feed/
│           ├── home.html
│           └── despre.html
├── templates/
│   └── base.html
└── manage.py
```

**Conținut relevant:**

- `feed/views.py` are funcțiile `home(request)` și `despre(request)`, fiecare apelând `render()` cu template-ul corespunzător.
- `feed/urls.py` are `app_name = 'feed'` și două rute: `path('', views.home, name='home')` și `path('despre/', views.despre, name='despre')`.
- `socialnet/urls.py` include rutele aplicației: `path('', include('feed.urls'))`.
- `templates/base.html` definește două block-uri: `{% block title %}` (pentru titlul tab-ului) și `{% block content %}` (pentru conținutul paginii). Conține header cu titlul site-ului, un meniu `<nav>` cu link-uri către Acasă și Despre, și un footer simplu cu copyright.
- Template-urile paginilor încep cu `{% extends 'base.html' %}` și suprascriu cele două block-uri.
- `feed/static/feed/style.css` e încărcat în `base.html` prin `{% load static %}` urmat de `<link rel="stylesheet" href="{% static 'feed/style.css' %}">` în `<head>`.

Dacă proiectul tău arată diferit, adaptează numele fișierelor și ale funcțiilor la ce ai tu — logica rămâne aceeași.

---

## Înainte să începi

Pornește serverul de dezvoltare:

```bash
python manage.py runserver
```

Verifică în browser că:

- `http://127.0.0.1:8000/` afișează pagina Acasă
- `http://127.0.0.1:8000/about/` afișează pagina Despre
- Vezi `(venv)` la începutul liniei de prompt în terminal

Dacă pagina nu se încarcă, sau primești o eroare, verifică:

- **Mediul virtual e activ?** Trebuie să vezi `(venv)` în prompt. Dacă lipsește, activează-l:
  ```bash
  # Mac/Linux
  source venv/bin/activate

  # Windows PowerShell
  venv\Scripts\Activate.ps1
  ```
- **Ești în folder-ul corect?** Trebuie să fii în folder-ul care conține `manage.py`.

---

## Cuprins

1. **Exercițiul 1** — Pagină Contact *(15 min)*
2. **Exercițiul 2** — Pagină FAQ cu structură semantică *(20 min)*
3. **Exercițiul 3** — Footer îmbunătățit cu link-uri către toate paginile *(15 min)*

🟡 **Pauză 5 minute**

4. **Exercițiul 4** — Extrage meniul într-un partial cu `{% include %}` *(15 min)*
5. **Exercițiul 5** — Pagină 404 personalizată *(20 min)*

---

## Exercițiul 1 — Pagină Contact *(15 min)*

### Ce facem

Adăugăm o a treia pagină statică cu informații de contact: email, oraș, link-uri sociale.

Pentru a adăuga orice pagină nouă în Django, sunt necesare trei modificări:

1. **View** — o funcție Python care primește o cerere și returnează un răspuns
2. **URL** — o rută care leagă o adresă (ex. `/contact/`) de funcția view
3. **Template** — un fișier HTML care definește cum arată pagina

### Pașii

**1.** Adaugă view-ul în `feed/views.py`. Fișierul deja conține funcțiile `home` și `despre`. Adaugă încă una la sfârșit:

```python
def contact(request):
    return render(request, 'feed/contact.html')
```

**Explicație:**

| Cod | Ce face |
|---|---|
| `def contact(request):` | Definim o funcție numită `contact`. Toate view-urile primesc `request` ca prim argument — un obiect cu informații despre cererea HTTP. |
| `render(request, 'feed/contact.html')` | `render()` caută template-ul specificat, îl procesează și returnează un răspuns HTTP cu HTML-ul rezultat. |

**2.** Adaugă URL-ul în `feed/urls.py`. În lista `urlpatterns`, adaugă un rând nou:

```python
path('contact/', views.contact, name='contact'),
```

Lista ta ar trebui să arate similar cu:

```python
urlpatterns = [
    path('', views.home, name='home'),
    path('despre/', views.despre, name='despre'),
    path('contact/', views.contact, name='contact'),
]
```

**Explicație:**

| Cod | Ce face |
|---|---|
| `path('contact/', ...)` | Ruta răspunde la URL-ul `/contact/`. |
| `views.contact` | Funcția care va fi apelată când cineva accesează acest URL. |
| `name='contact'` | Numele intern al rutei. Îl vom folosi în template-uri pentru a construi link-uri fără să scriem URL-ul hardcodat. |

**3.** Creează template-ul `feed/templates/feed/contact.html`:

```html
{% extends 'base.html' %}

{% block title %}Contact · SocialNet{% endblock %}

{% block content %}
    <h2>Contactează-ne</h2>
    <p>Ai întrebări, sugestii sau vrei să colaborăm? Scrie-ne.</p>

    <h3>Date de contact</h3>
    <ul>
        <li><strong>Email:</strong> contact@socialnet.ro</li>
        <li><strong>Oraș:</strong> București, România</li>
        <li><strong>Program:</strong> Luni–Vineri, 09:00–17:00</li>
    </ul>

    <h3>Urmărește-ne</h3>
    <ul>
        <li><a href="https://github.com" target="_blank">GitHub</a></li>
        <li><a href="https://linkedin.com" target="_blank">LinkedIn</a></li>
    </ul>

    <p><em>Notă: SocialNet e un proiect didactic. Datele de mai sus sunt fictive.</em></p>
{% endblock %}
```

**Explicație:**

| Element | Ce face |
|---|---|
| `{% extends 'base.html' %}` | Pagina moștenește structura din `base.html` (header, footer, meniu). Acest tag trebuie să fie **prima linie** a fișierului. |
| `{% block title %}...{% endblock %}` | Suprascriem block-ul `title` definit în `base.html`. Textul dintre tag-uri devine titlul tab-ului browser-ului. |
| `{% block content %}...{% endblock %}` | Conținutul specific paginii. Ce e între tag-uri va fi inserat în `base.html` exact unde apare `{% block content %}`. |
| `target="_blank"` | Atribut HTML standard. Deschide link-ul într-un tab nou. |

**4.** Adaugă link-ul către pagina Contact în meniul de navigație. Deschide `templates/base.html`. Găsește elementul `<nav>` și adaugă încă un link:

```html
<a href="{% url 'feed:contact' %}">Contact</a>
```

Pune-l între link-ul "Despre" existent și sfârșitul navigației.

**Explicație tag-ului `{% url %}`:**

`{% url 'feed:contact' %}` construiește URL-ul rutei numite `contact` din aplicația `feed`. Sintaxa `'app_name:nume_rută'`. Dacă într-o zi schimbăm URL-ul de la `/contact/` la `/cum-ne-contactezi/`, link-ul se actualizează automat — nu trebuie să modificăm template-ul.

**5.** Salvează tot. Reîncarcă pagina în browser.

### ✅ Verificare

- [ ] `http://127.0.0.1:8000/contact/` afișează pagina de contact
- [ ] Tab-ul browser-ului afișează "Contact · SocialNet"
- [ ] Link-ul "Contact" apare în meniu pe toate paginile (Acasă, Despre, Contact)
- [ ] Header-ul și footer-ul apar și pe pagina Contact (vin din `base.html`)

### 💭 De ce am făcut așa

Adăugarea unei pagini noi presupune întotdeauna trei modificări: **view + URL + template**. Cu cât exersezi mai mult acest pattern, cu atât devine reflex. La exercițiile următoare vei face exact aceeași secvență.

---

## Exercițiul 2 — Pagină FAQ cu structură semantică *(20 min)*

### Ce facem

O pagină de Întrebări Frecvente, cu structură HTML semantică folosind `<details>` și `<summary>` — elemente HTML native pentru conținut expandabil. Click pe întrebare deschide răspunsul. Fără JavaScript.

### Pașii

**1.** View nou în `feed/views.py`:

```python
def faq(request):
    return render(request, 'feed/faq.html')
```

**2.** URL în `feed/urls.py`:

```python
path('faq/', views.faq, name='faq'),
```

Adaugă-l după ruta `contact`.

**3.** Template `feed/templates/feed/faq.html`:

```html
{% extends 'base.html' %}

{% block title %}Întrebări frecvente · SocialNet{% endblock %}

{% block content %}
    <h2>Întrebări frecvente</h2>
    <p>Răspunsuri la cele mai comune întrebări despre SocialNet.</p>

    <section class="faq-list">
        <details>
            <summary>Ce este SocialNet?</summary>
            <p>SocialNet este o mini rețea socială, construită ca proiect didactic
            în cadrul cursului de Django. Permite utilizatorilor să posteze mesaje
            scurte, să comenteze și să urmărească alte conturi.</p>
        </details>

        <details>
            <summary>Este gratuit?</summary>
            <p>Da. SocialNet este complet gratuit și nu colectează date personale
            în scopuri comerciale.</p>
        </details>

        <details>
            <summary>Cu ce tehnologii este construit?</summary>
            <p>Backend-ul este construit cu Python și Django. Frontend-ul folosește
            HTML, CSS și (în lecțiile viitoare) JavaScript. Datele sunt stocate
            într-o bază SQLite în dezvoltare și PostgreSQL în producție.</p>
        </details>

        <details>
            <summary>Pot contribui la proiect?</summary>
            <p>Cu siguranță! SocialNet este open-source. Vezi pagina
            <a href="{% url 'feed:contact' %}">Contact</a> pentru detalii.</p>
        </details>

        <details>
            <summary>Unde îmi sunt stocate datele?</summary>
            <p>Datele tale sunt stocate pe serverele noastre, criptate. Nu sunt
            partajate cu terți și pot fi șterse oricând la cererea ta.</p>
        </details>
    </section>
{% endblock %}
```

**Explicație elementelor HTML:**

| Element | Ce face |
|---|---|
| `<section>` | Grup de conținut înrudit. Pentru CSS și accesibilitate. |
| `<details>` | Container expandabil. Browser-ul îl gestionează singur — click pe `<summary>` îl deschide/închide. |
| `<summary>` | Textul vizibil în starea închisă. La click, se deschide restul. |

**4.** Stilizează FAQ-ul. Deschide `feed/static/feed/style.css` și adaugă la final:

```css
.faq-list details {
    border: 1px solid #ddd;
    border-radius: 4px;
    padding: 0.8rem 1rem;
    margin-bottom: 0.5rem;
}

.faq-list summary {
    font-weight: bold;
    cursor: pointer;
    padding: 0.3rem 0;
}

.faq-list details[open] summary {
    margin-bottom: 0.5rem;
}

.faq-list p {
    margin: 0;
    color: #444;
}
```

**Explicație CSS:**

| Selector | Ce face |
|---|---|
| `.faq-list details` | Stilizează fiecare bloc întrebare-răspuns. |
| `.faq-list summary` | Stilizează întrebarea (titlul). `cursor: pointer` arată că elementul e clicabil. |
| `.faq-list details[open] summary` | Selector special: aplică stilul doar când blocul `<details>` e deschis. Atributul `[open]` apare automat când utilizatorul face click. |

**5.** Adaugă link în meniul de navigație din `base.html`:

```html
<a href="{% url 'feed:faq' %}">FAQ</a>
```

**6.** Salvează tot. Testează pagina la `http://127.0.0.1:8000/faq/` — click pe întrebări, ar trebui să se deschidă/închidă.

### ✅ Verificare

- [ ] `http://127.0.0.1:8000/faq/` afișează pagina FAQ
- [ ] Click pe o întrebare deschide răspunsul
- [ ] Click din nou îl închide
- [ ] Link-ul `<a>` din răspunsul "Pot contribui la proiect?" către pagina Contact funcționează
- [ ] Stilizarea CSS s-a aplicat (chenare, cursor pointer pe întrebări)

### 💭 De ce am făcut așa

- **Elementele HTML semantice** (`<details>`, `<summary>`, `<section>`) au sens fără CSS sau JS. Browser-ul știe să le interpreteze. Asta ajută cu accesibilitatea (cititorii de ecran le înțeleg) și cu SEO (motoarele de căutare le indexează corect).
- **Selectorul `[open]`** e un truc CSS util: aplici stiluri doar când un element are un atribut anume.

---

## Exercițiul 3 — Footer îmbunătățit cu link-uri către toate paginile *(15 min)*

### Ce facem

Footer-ul actual conține doar copyright. Hai să-l îmbogățim cu link-uri rapide către toate paginile + un text descriptiv. Tot codul merge în `base.html` — un singur loc, schimbarea apare pe toate paginile.

Aceasta e puterea pe care `{% extends %}` o oferă: modifici `base.html`, schimbarea se propagă în toate paginile care îl extind.

### Pașii

**1.** Deschide `templates/base.html`. Găsește elementul `<footer>` existent. Înlocuiește-l complet cu:

```html
<footer>
    <div class="footer-content">
        <div class="footer-section">
            <h3>SocialNet</h3>
            <p>O mini rețea socială construită cu Django pentru a învăța dezvoltarea web modernă.</p>
        </div>

        <div class="footer-section">
            <h3>Pagini</h3>
            <ul>
                <li><a href="{% url 'feed:home' %}">Acasă</a></li>
                <li><a href="{% url 'feed:despre' %}">Despre</a></li>
                <li><a href="{% url 'feed:faq' %}">FAQ</a></li>
                <li><a href="{% url 'feed:contact' %}">Contact</a></li>
            </ul>
        </div>

        <div class="footer-section">
            <h3>Resurse</h3>
            <ul>
                <li><a href="https://docs.djangoproject.com" target="_blank">Documentație Django</a></li>
                <li><a href="https://developer.mozilla.org" target="_blank">MDN Web Docs</a></li>
            </ul>
        </div>
    </div>

    <div class="footer-bottom">
        <p>&copy; 2026 SocialNet. Curs Django.</p>
    </div>
</footer>
```

**2.** Adaugă stilizarea în `feed/static/feed/style.css`:

```css
footer {
    background: #f5f5f5;
    padding: 2rem 1rem 1rem;
    margin-top: 3rem;
    border-top: 2px solid #0b6e4f;
}

.footer-content {
    display: flex;
    flex-wrap: wrap;
    gap: 2rem;
    max-width: 1000px;
    margin: 0 auto;
}

.footer-section {
    flex: 1;
    min-width: 200px;
}

.footer-section h3 {
    color: #0b6e4f;
    margin-bottom: 0.5rem;
}

.footer-section ul {
    list-style: none;
    padding: 0;
}

.footer-section ul li {
    margin-bottom: 0.3rem;
}

.footer-section a {
    color: #333;
    text-decoration: none;
}

.footer-section a:hover {
    text-decoration: underline;
}

.footer-bottom {
    text-align: center;
    margin-top: 1.5rem;
    padding-top: 1rem;
    border-top: 1px solid #ddd;
    color: #666;
    font-size: 0.9rem;
}
```

**Explicație CSS:**

| Proprietate | Ce face |
|---|---|
| `display: flex; flex-wrap: wrap` | Cele 3 secțiuni stau pe orizontală pe ecrane mari, una sub alta pe mobil. |
| `flex: 1` | Fiecare secțiune ocupă spațiu egal. |
| `min-width: 200px` | Pe ecrane înguste, secțiunile încep să se așeze pe rânduri noi. |
| `gap: 2rem` | Spațiu între secțiuni. |
| `list-style: none` | Elimină bullet-urile din listele `<ul>`. |

**3.** Salvează. Reîncarcă orice pagină — vezi footer-ul nou. Verifică că arată identic pe Acasă, Despre, FAQ, Contact.

### ✅ Verificare

- [ ] Footer-ul are 3 coloane: SocialNet (descriere), Pagini, Resurse
- [ ] Toate link-urile interne (Acasă, Despre, FAQ, Contact) funcționează
- [ ] Link-urile externe (Django docs, MDN) se deschid în tab nou
- [ ] Pe orice pagină din site, footer-ul arată identic

### 💭 De ce am făcut așa

Aici vezi puterea moștenirii de template (`{% extends %}`): **am modificat un singur fișier** (`base.html`) și schimbarea apare pe toate paginile. Dacă footer-ul ar fi fost copiat în fiecare template, ar fi trebuit să facem 4 modificări identice.

---

🟡 **Pauză 5 minute** — întinde-ți spatele, bea apă.

---

## Exercițiul 4 — Extrage meniul într-un partial cu `{% include %}` *(15 min)*

### Ce facem

Acum avem mai multe pagini și meniul de navigare e în `base.html`, alături de header și footer. Pentru organizare mai bună (și pentru lucruri mai mari, ca de exemplu meniuri diferite pentru utilizatori logați vs nelogați mai târziu), e bine să extragem meniul într-un fișier separat.

Tag-ul Django pentru a insera conținutul unui fișier în alt template e `{% include %}`.

**Diferența `{% extends %}` vs `{% include %}`:**

- `{% extends 'base.html' %}` se folosește la **începutul** unei pagini complete. Spune "moștenesc structura din `base.html` și completez block-urile".
- `{% include 'partials/_navbar.html' %}` se folosește **în interiorul** unui template, în orice loc. Spune "inserează conținutul fișierului ăsta exact aici".

Pentru pagini complete folosești `extends`. Pentru bucăți reutilizabile (navbar, footer, sidebar, card-uri) folosești `include`.

### Pașii

**1.** Creează un folder nou și un fișier înăuntru: `templates/partials/_navbar.html`

Structura folder-ului `templates/` ar trebui să arate acum așa:

```
templates/
├── base.html
└── partials/
    └── _navbar.html
```

> **Convenția cu underscore la început:** numele fișierelor partial începe cu `_` (`_navbar.html`, `_footer.html`) ca să le distingi vizual de paginile complete. E o convenție foarte răspândită, nu o cerință tehnică — Django nu impune asta.

**2.** Pune în `templates/partials/_navbar.html` conținutul actual al meniului tău. Tăie elementul `<nav>` din `base.html` (cu `Ctrl+X` sau `Cmd+X`) și lipește-l în `_navbar.html`. Fișierul ar trebui să arate cam așa:

```html
<nav>
    <a href="{% url 'feed:home' %}">Acasă</a>
    <a href="{% url 'feed:despre' %}">Despre</a>
    <a href="{% url 'feed:faq' %}">FAQ</a>
    <a href="{% url 'feed:contact' %}">Contact</a>
</nav>
```

(Structura ta poate fi ușor diferită — folosește exact ce aveai în `base.html`. Dacă aveai meniul într-un `<ul>` cu `<li>`-uri, păstrează acea structură.)

**3.** În `base.html`, în locul unde era meniul (acum gol), pune:

```html
{% include 'partials/_navbar.html' %}
```

**Explicație:** când Django procesează `base.html`, acest tag e înlocuit cu conținutul fișierului `partials/_navbar.html` exact ca și cum l-ai fi scris direct acolo. Rezultatul HTML final e identic — diferența e doar în organizarea codului sursă.

**4.** Salvează tot. Reîncarcă pagina. Vizual, **nimic nu trebuie să se schimbe** — meniul arată exact la fel. Dar acum codul e organizat mai bine.

### ✅ Verificare

- [ ] Pe toate paginile, meniul arată la fel ca înainte
- [ ] Link-urile încă funcționează
- [ ] Fișierul `templates/partials/_navbar.html` există și conține codul meniului
- [ ] În `base.html`, în locul meniului, vezi `{% include 'partials/_navbar.html' %}`
- [ ] Codul HTML al paginii (clic dreapta → View Source) arată identic cu înainte — `<nav>` și link-urile sunt acolo, chiar dacă în template sursă apar prin `{% include %}`

### 💭 De ce am făcut așa

- **Refactoring fără schimbare vizibilă** — un concept important. Codul e mai curat și mai organizat, dar utilizatorul nu vede nicio diferență. Ai eliminat datorie tehnică.
- **`base.html` devine mai scurt și mai citibil**: conține structura mare (head, body, header, main, footer) și deleagă bucățile complexe (navbar) la fișiere separate.

### 🎯 Bonus opțional

Dacă mai ai timp, extrage și footer-ul într-un partial: `templates/partials/_footer.html`. Înlocuiește-l în `base.html` cu `{% include 'partials/_footer.html' %}`. Acum `base.html` devine foarte scurt și clar — doar structura mare + două include-uri.

---

## Exercițiul 5 — Pagină 404 personalizată *(20 min)*

### Ce facem

Când un utilizator accesează un URL care nu există (de ex. `/pagina-inexistenta/`), Django generează automat o eroare 404 ("Not Found"). În mod implicit, în dezvoltare vede o pagină tehnică detaliată; în producție, o pagină generică foarte austeră. Hai să-i facem una proprie, prietenoasă, cu sugestii de unde să meargă mai departe.

### Despre setarea `DEBUG`

Django are o setare numită `DEBUG` în `socialnet/settings.py` care controlează comportamentul la erori:

- **`DEBUG = True`** — pentru dezvoltare. La orice eroare, Django afișează o pagină tehnică cu stack trace, variabile, request data. Util pentru debugging. Servește automat și fișierele statice (CSS, imagini).
- **`DEBUG = False`** — pentru producție. La erori, Django afișează pagini scurte și nu expune detalii tehnice (motiv de securitate). Folosește template-ul tău custom dacă există.

Pentru a testa pagina 404 personalizată, trebuie să simulăm temporar comportamentul de producție.

### Pașii

**1.** Deschide `socialnet/settings.py`. Găsește linia:

```python
DEBUG = True
```

Schimbă temporar la:

```python
DEBUG = False
```

În același fișier, găsește:

```python
ALLOWED_HOSTS = []
```

Schimbă la:

```python
ALLOWED_HOSTS = ['localhost', '127.0.0.1']
```

> **De ce `ALLOWED_HOSTS`?** Cu `DEBUG=False`, Django cere lista explicită de domenii permise (protecție contra unui tip de atac numit "Host header injection"). În dezvoltare local, permitem doar `localhost` și `127.0.0.1`.

**2.** Repornește serverul. Apasă `Ctrl+C` în terminal pentru a-l opri, apoi:

```bash
python manage.py runserver
```

> **De ce restart manual?** Schimbările în `settings.py` nu sunt detectate de auto-reload — trebuie restart explicit.

**3.** Accesează un URL inexistent: `http://127.0.0.1:8000/aceasta-pagina-nu-exista/`.

Ar trebui să vezi o pagină standard, austeră, cu mesaj de tipul: "Not Found — The requested resource was not found on this server."

Aceasta e pagina implicită Django pentru 404 când `DEBUG=False`. O vom înlocui.

**4.** Creează template-ul tău: `templates/404.html`.

> **Atenție la locație:** fișierul merge **direct în `templates/`**, nu sub `templates/feed/` sau alt sub-folder. Django caută template-urile pentru erori (404, 500, 403, 400) la nivel global, în root-ul folder-ului `templates/`.

Conținut:

```html
{% extends 'base.html' %}

{% block title %}Pagina nu a fost găsită · SocialNet{% endblock %}

{% block content %}
    <div class="error-page">
        <h2>404 — Pagina nu a fost găsită</h2>
        <p class="lead">Hopa! Pagina pe care o cauți nu există sau a fost mutată.</p>

        <p>Câteva sugestii:</p>
        <ul>
            <li>Verifică dacă ai scris corect URL-ul</li>
            <li>Întoarce-te la <a href="{% url 'feed:home' %}">pagina principală</a></li>
            <li>Răsfoiește <a href="{% url 'feed:faq' %}">întrebările frecvente</a></li>
            <li>Sau <a href="{% url 'feed:contact' %}">contactează-ne</a> dacă crezi că e o eroare</li>
        </ul>
    </div>
{% endblock %}
```

**5.** Stilizează minim. În `feed/static/feed/style.css`, adaugă:

```css
.error-page {
    text-align: center;
    padding: 3rem 1rem;
    max-width: 600px;
    margin: 0 auto;
}

.error-page h2 {
    font-size: 2rem;
    color: #c0392b;
    margin-bottom: 1rem;
}

.error-page .lead {
    font-size: 1.2rem;
    color: #555;
    margin-bottom: 2rem;
}

.error-page ul {
    text-align: left;
    display: inline-block;
}
```

**6.** Repornește serverul (Ctrl+C, apoi `python manage.py runserver`). Schimbările în settings necesită restart.

**7.** Accesează din nou `http://127.0.0.1:8000/pagina-inexistenta/`. Ar trebui să vezi pagina ta personalizată, cu header, meniu și footer din `base.html`, plus mesajul prietenos cu link-uri.

> **Observație:** cu `DEBUG=False`, fișierele CSS s-ar putea să nu se încarce (Django nu mai servește automat fișierele statice). Pagina va arăta nestilizată, dar conținutul HTML va fi corect. E ok pentru testare — în producție un server separat (nginx) va servi CSS-ul.

**8.** **IMPORTANT — readu `DEBUG=True` înapoi:**

```python
DEBUG = True
```

Pentru dezvoltare ai nevoie de pagina tehnică detaliată (cu stack trace) când apar erori reale. `DEBUG=False` în dezvoltare local va face ca:
- Erorile de cod să apară ca 500 Server Error generic, fără detalii
- Fișierele CSS și imaginile să nu se mai încarce automat
- Modificările în `settings.py` să nu fie reflectate fără restart

Lasă `DEBUG=False` doar pentru testarea explicită a paginilor de eroare sau pentru producție.

**9.** Repornește serverul după modificarea `DEBUG`. Verifică că paginile normale funcționează din nou cu CSS aplicat.

### ✅ Verificare

- [ ] Cu `DEBUG=False`, accesarea unui URL inexistent afișează pagina ta 404 personalizată
- [ ] Pagina 404 are header, meniu și footer (din `base.html`)
- [ ] Link-urile sugerate funcționează (Acasă, FAQ, Contact)
- [ ] Ai readus `DEBUG=True` la final
- [ ] Cu `DEBUG=True`, pagina inexistentă afișează din nou pagina tehnică detaliată Django (asta e normal pentru dezvoltare)
- [ ] Paginile normale (Acasă, Despre etc.) funcționează cu CSS aplicat după ce ai readus `DEBUG=True`

### 💭 De ce am făcut așa

- **Pagina 404 prietenoasă** e parte din experiența utilizatorului. O pagină tehnică sau goală e enervantă; una cu sugestii e profesional.
- **Locația `templates/404.html`** e o convenție Django — caută la nivel global, nu sub un sub-folder de aplicație. Aceeași regulă se aplică pentru `500.html` (Server Error), `403.html` (Forbidden), `400.html` (Bad Request).
- **`DEBUG=True` vs `False`** e un comutator important. În dezvoltare ai nevoie de informații tehnice când greșești. În producție, niciodată — afișarea de stack trace-uri publicului e o vulnerabilitate de securitate (expune cod, structura bazei de date, paths de server).

---

## 🏆 Felicitări!

Ai consolidat prin practică conceptele Django de bază. Acum proiectul tău are:

- 4 pagini funcționale (Acasă, Despre, FAQ, Contact)
- Footer bogat cu link-uri organizate pe coloane
- Meniu reutilizabil într-un partial separat
- Pagină 404 personalizată
- CSS organizat și aplicat consistent

---

## 🎯 Provocări pentru acasă (opționale)

Dacă mai ai timp și vrei să exersezi în plus:

**1. Pagină Termeni și condiții** la `/termeni/` — text legal fictiv organizat în secțiuni cu `<h3>` (folosește exact aceeași structură ca la Contact: view + URL + template).

**2. Pagină Politică de confidențialitate** la `/confidentialitate/` — similar cu termenii. Adaugă link-urile în footer la secțiunea "Pagini".

**3. Header alternativ pentru pagina principală.** În `base.html`, adaugă un block nou între header și main:

```html
{% block hero %}{% endblock %}
```

În `home.html`, suprascrie acest block cu un mesaj de bun venit mare:

```html
{% block hero %}
    <div class="hero">
        <h2>Bine ai venit la SocialNet!</h2>
        <p>O comunitate prietenoasă, simplă și deschisă.</p>
    </div>
{% endblock %}
```

În alte pagini, lasă block-ul fără override — va fi gol. (Block-urile fără conținut definit în pagina copil nu apar în output.)

**4. Variabile pasate la template (context).** Modifică una din funcțiile din `views.py` să paseze date la template:

```python
def home(request):
    return render(request, 'feed/home.html', {
        'site_name': 'SocialNet',
        'tagline': 'Conectează-te. Simplu.',
    })
```

Dicționarul al treilea argument se numește **context** — datele disponibile în template. Folosește-le în `home.html` cu sintaxa `{{ nume_variabilă }}`:

```html
<h2>{{ site_name }}</h2>
<p>{{ tagline }}</p>
```

Acesta e un concept fundamental — îl vei folosi mult în lecțiile următoare când vom afișa date dinamice (postări, comentarii, etc.).

---

## 🛠️ Capcane comune

### "Pagina mea nouă afișează 404"

**Cauză:** ai uitat unul din cei 3 pași (view, URL, template).

**Soluție:**
- Verifică în `feed/views.py` că funcția există și nu are erori de sintaxă
- Verifică în `feed/urls.py` că URL-ul e adăugat în `urlpatterns` cu virgulă la final
- Verifică că template-ul există la calea corectă

### `TemplateDoesNotExist`

**Cauză:** Django nu găsește template-ul.

**Soluție:**
- Pentru template-uri ale unei aplicații, atenție la dublarea numelui aplicației: `feed/templates/feed/contact.html`, NU `feed/templates/contact.html`. Dublarea e intenționată — ajută Django să distingă între aplicații cu fișiere cu același nume.
- Pentru template-uri globale (404, base): direct în `templates/`, nu sub un sub-folder
- Verifică majuscule/minuscule în numele fișierului (contează pe Mac/Linux, nu și pe Windows)

### `NoReverseMatch: 'feed:contact' is not a registered namespace`

**Cauză:** ai adăugat URL-ul în `urls.py` dar nu ai pus și `name='contact'`. Sau lipsește `app_name = 'feed'` la începutul fișierului `feed/urls.py`.

**Soluție:** verifică ambele.

### "CSS-ul nu se aplică pentru noile elemente"

**Cauze posibile:**
- Browser cu cache → hard refresh (Ctrl+Shift+R sau Cmd+Shift+R pe Mac)
- Selector greșit → verifică în DevTools (F12 → Inspect Element) ce class-uri are elementul
- Server n-a luat modificările → de obicei Django reîncarcă automat fișierele Python, dar CSS-ul e servit din `static/` și browser-ul îl cache-uiește. Hard refresh rezolvă.

### "După `DEBUG=False` nu se mai afișează CSS-ul"

**Cauză:** cu `DEBUG=False`, Django nu mai servește automat fișierele statice. Asta e comportament corect — în producție le servește alt server (nginx).

**Soluție:** pentru testare 404, ignoră lipsa CSS-ului — ai oricum o pagină funcțională. Pentru dezvoltare normală, lasă `DEBUG=True`.

### Mediul virtual nu e activ

**Simptome:** comenzile Django dau erori ciudate, sau `python manage.py` zice că nu găsește Django.

**Soluție:** activează mediul virtual:

```bash
# Mac/Linux
source venv/bin/activate

# Windows PowerShell
venv\Scripts\Activate.ps1
```

După activare, prompt-ul tău trebuie să arate `(venv)` la început. Dacă nu vezi `(venv)`, ceva nu a mers — verifică că ești în folder-ul corect și că folder-ul `venv/` există.
