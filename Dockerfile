# Serves the static SardIA website with nginx (used by Easypanel on the VPS)
FROM nginx:alpine
COPY . /usr/share/nginx/html
EXPOSE 80
