FROM nginx:stable-alpine3.23-perl

WORKDIR /app

COPY requirements.txt .
COPY app.py .

EXPOSE 8085

CMD ["sh", "-c", "python app.py & nginx -g 'daemon off;'"]