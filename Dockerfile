FROM python:3.9
COPY . .
EXPOSE 3111
RUN pip install -r requirements.txt
RUN python init_db.py
CMD [ "python", "app.py" ]
