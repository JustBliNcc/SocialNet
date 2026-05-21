
### Proiect nou

`cd nume_proiect (optionala)`

1. Creaza virtual environment

- Comanda windows: `python -m venv venv`
- Comanda mac/linux: `python3 -m venv venv`

2. Activeaza virtual environment
- Comanda windows (CMD): `venv\Scripts\activate.bat`
- Comanda windows (PowerShell): `venv\Scripts\activate.ps1`
- Comanda mac/linux: `source venv/bin/activate`

3. Instaleaza Django
- Comanda windows/mac/linux: `pip install django `

4. Creaza template/scaffold/sablon pentru Django
- Comanda windows/mac/linux: `django-admin startproject socialnet_django .`

### Proiect deja cu toti pasii facuti

1. Activeaza virtual environment
- Comanda windows (CMD): `venv\Scripts\activate.bat`
- Comanda windows (PowerShell): `venv\Scripts\activate.ps1`
- Comanda mac/linux: `source venv/bin/activate`

2. Pornesti serverul de dezvoltare (development)
- Comanda windows: `python manage.py runserver`
- Comanda mac/linux: `python3 manage.py runserver`