FROM nginx:alpine
RUN printf 'server{listen 80;root /usr/share/nginx/html;index index.html;add_header X-Robots-Tag "noindex, nofollow" always;error_page 404 /404.html;location = /404.html{internal;}location /{try_files $uri $uri/index.html =404;}}' > /etc/nginx/conf.d/default.conf
COPY . /usr/share/nginx/html/
