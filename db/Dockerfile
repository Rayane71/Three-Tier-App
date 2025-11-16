FROM postgres:16
ENV POSTGRES_USER=admin
ENV POSTGRES_PASSWORD=admin
ENV POSTGRES_DB=mydb
COPY init.sql /docker-entrypoint-initdb.d/

