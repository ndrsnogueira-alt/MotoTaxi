# Script para configurar el backend de MotoTaxi
# Ejecútalo desde PowerShell en la carpeta backend

python -m venv venv
.\venv\Scripts\Activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
