# Serves the static SardIA website with nginx (used by Easypanel on the VPS)
FROM nginx:alpine
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY . /usr/share/nginx/html
RUN rm -f /usr/share/nginx/html/nginx.conf
EXPOSE 80
