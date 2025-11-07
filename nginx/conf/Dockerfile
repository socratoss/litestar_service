FROM nginx:latest

RUN rm /etc/nginx/conf.d/default.conf

COPY conf/nginx.conf /etc/nginx/conf.d/default.conf

COPY ssl/default /etc/ssl/default

COPY ssl/.well-known /opt/offersAdmin/.well-known
