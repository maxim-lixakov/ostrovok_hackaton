#!/bin/sh

# Check if SSL certificates exist
if [ -f "/etc/nginx/ssl/certificate.crt" ] && [ -f "/etc/nginx/ssl/certificate.key" ]; then
    echo "SSL certificates found, using production configuration"
    cp /etc/nginx/nginx.conf /etc/nginx/nginx.conf.backup
    # nginx.conf is already the production config
else
    echo "SSL certificates not found, using development configuration"
    cp /etc/nginx/nginx-dev.conf /etc/nginx/nginx.conf
fi

# Start nginx
exec nginx -g "daemon off;"
