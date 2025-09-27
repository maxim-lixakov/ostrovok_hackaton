FROM nginx:stable-alpine

# Install curl for health checks
RUN apk add --no-cache curl

# Copy nginx configurations
COPY nginx.conf /etc/nginx/nginx.conf
COPY nginx-dev.conf /etc/nginx/nginx-dev.conf
COPY start-nginx.sh /start-nginx.sh

# Create SSL directory
RUN mkdir -p /etc/nginx/ssl

# Copy SSL certificates (if they exist)
COPY ssl/ /etc/nginx/ssl/

# Nginx user already exists in the base image

# Set proper permissions for SSL files
RUN chmod 600 /etc/nginx/ssl/certificate.key 2>/dev/null || true && \
    chmod 644 /etc/nginx/ssl/certificate.crt 2>/dev/null || true && \
    chmod 644 /etc/nginx/ssl/certificate_ca.crt 2>/dev/null || true

# Create log directories
RUN mkdir -p /var/log/nginx && \
    chown -R nginx:nginx /var/log/nginx

# Expose ports
EXPOSE 80 443

# Health check
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD curl -f http://localhost/health || exit 1

# Make start script executable
RUN chmod +x /start-nginx.sh

# Start nginx with configuration selection
CMD ["/start-nginx.sh"]
