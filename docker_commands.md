## Docker commands used to build the application 
`docker build . -t techtrends`

## Docker commands used to run the application
`docker run -p 7111:3111 techtrends:latest`

## Docker commands used to get the application logs
`docker logs wonderful_lichterman`

## Logs from the container running the TechTrends application
```
* Serving Flask app 'app'
* Debug mode: off
WARNING: This is a development server. Do not use it in a production deployment. Use a production WSGI server instead.
* Running on all addresses (0.0.0.0)
* Running on http://127.0.0.1:3111
* Running on http://10.0.2.15:3111
Press CTRL+C to quit
10.0.2.15 - - [21/Dec/2026 15:37:59] "GET / HTTP/1.1" 200 -
10.0.2.15 - - [21/Dec/2026 15:37:59] "GET /static/css/main.css HTTP/1.1" 200 -
10.0.2.15 - - [21/Dec/2026 15:37:59] "GET /favicon.ico HTTP/1.1" 404 -
Article "2020 CNCF Annual Report" retrieved!
10.0.2.15 - - [21/Dec/2026 15:38:03] "GET /1 HTTP/1.1" 200 -
10.0.2.15 - - [21/Dec/2026 15:38:03] "GET /static/css/main.css HTTP/1.1" 200 -
10.0.2.15 - - [21/Dec/2026 15:38:03] "GET /favicon.ico HTTP/1.1" 404 -
```
