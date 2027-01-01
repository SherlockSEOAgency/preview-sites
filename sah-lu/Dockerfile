FROM nginx:alpine
RUN printf 'server{listen 80;root /usr/share/nginx/html;index index.html;absolute_redirect off;gzip on;gzip_types image/svg+xml;add_header X-Robots-Tag "noindex, nofollow, noarchive" always;location /{try_files $uri $uri/ =404;}}' > /etc/nginx/conf.d/default.conf
COPY . /usr/share/nginx/html
RUN rm /usr/share/nginx/html/Dockerfile
