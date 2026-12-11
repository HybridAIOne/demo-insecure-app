FROM python:3.9
WORKDIR /srv/app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
# Kein USER -> Container laeuft als root
CMD ["gunicorn", "-b", "0.0.0.0:8000", "app:create_app()"]
