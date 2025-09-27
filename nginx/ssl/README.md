# SSL Certificate Setup for mtsetl.ru

This directory contains the SSL certificates needed for HTTPS configuration of your domain mtsetl.ru.

## Files to Replace

Replace the following `.example` files with your actual SSL certificate files:

1. **certificate.crt.example** → **certificate.crt**
   * Your domain certificate for mtsetl.ru
   * Contains: `-----BEGIN CERTIFICATE-----` to `-----END CERTIFICATE-----`

2. **certificate.key.example** → **certificate.key**
   * Your private key file
   * Contains: `-----BEGIN PRIVATE KEY-----` to `-----END PRIVATE KEY-----`
   * **IMPORTANT**: Keep this file secure with permissions 600

3. **certificate_ca.crt.example** → **certificate_ca.crt**
   * Your CA (root) certificate
   * Contains: `-----BEGIN CERTIFICATE-----` to `-----END CERTIFICATE-----`

4. **certificate.csr.example** → **certificate.csr**
   * Your Certificate Signing Request (for reference only)
   * Not used by nginx but kept for future renewals

## Deployment Steps

1. Upload your real certificate files to this directory on your server
2. Remove the `.example` extensions from the filenames
3. Set proper permissions:
   ```bash
   chmod 600 certificate.key
   chmod 644 certificate.crt certificate_ca.crt certificate.csr
   ```
4. Restart nginx to apply the new configuration:
   ```bash
   docker-compose restart nginx
   # or if running nginx directly:
   sudo systemctl restart nginx
   ```

## File Locations in Container

The nginx configuration expects these files at:
* `/etc/nginx/ssl/certificate.crt`
* `/etc/nginx/ssl/certificate.key`
* `/etc/nginx/ssl/certificate_ca.crt`

## Verification

After deployment, verify HTTPS is working:
1. Visit https://mtsetl.ru
2. Check that HTTP redirects to HTTPS
3. Verify the SSL certificate in your browser
4. Test the health endpoint: https://mtsetl.ru/health

## Troubleshooting

* Check nginx error logs: `docker-compose logs nginx`
* Verify certificate files are readable by nginx
* Ensure all certificate files are in PEM format
* Check that the domain name in the certificate matches mtsetl.ru

## Getting SSL Certificates

### Option 1: Let's Encrypt (Free)
```bash
# Install certbot
sudo apt-get install certbot

# Get certificate
sudo certbot certonly --standalone -d mtsetl.ru -d www.mtsetl.ru

# Copy certificates to nginx/ssl/
sudo cp /etc/letsencrypt/live/mtsetl.ru/fullchain.pem nginx/ssl/certificate.crt
sudo cp /etc/letsencrypt/live/mtsetl.ru/privkey.pem nginx/ssl/certificate.key
sudo cp /etc/letsencrypt/live/mtsetl.ru/chain.pem nginx/ssl/certificate_ca.crt
```

### Option 2: Self-Signed (Testing)
```bash
# Generate self-signed certificate for testing
openssl req -x509 -newkey rsa:4096 -keyout nginx/ssl/certificate.key -out nginx/ssl/certificate.crt -days 365 -nodes -subj "/CN=mtsetl.ru"

# For self-signed, use the same file for CA
cp nginx/ssl/certificate.crt nginx/ssl/certificate_ca.crt
```

### Option 3: Commercial Certificate
Purchase from a Certificate Authority like DigiCert, Comodo, etc., and follow their instructions for certificate installation.
