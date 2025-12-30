# Django POS & Payroll System - Deployment Guide

## Prerequisites

- Docker and Docker Compose installed
- Git (optional, for version control)

## Quick Start with Docker

### 1. Clone or Navigate to Project

```bash
cd /home/dieudonne/Documents/ges_stock/django_pos_system
```

### 2. Build and Start Services

```bash
docker-compose up -d --build
```

This will start:
- PostgreSQL database on port 5432
- Django application on port 8000
- Nginx on port 80

### 3. Access the Application

- **Application**: http://localhost/
- **Admin Panel**: http://localhost/admin/

**Default Superuser Credentials:**
- Username: `admin`
- Password: `admin123`

### 4. Generate Sample Data (Optional)

```bash
docker-compose exec web python manage.py generate_sample_data
```

## Local Development (Without Docker)

### 1. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment

```bash
cp .env.example .env
# Edit .env if needed (defaults to SQLite)
```

### 4. Run Migrations

```bash
python manage.py migrate
```

### 5. Create Superuser

```bash
python manage.py createsuperuser
```

### 6. Generate Sample Data

```bash
python manage.py generate_sample_data
```

### 7. Collect Static Files

```bash
python manage.py collectstatic
```

### 8. Run Development Server

```bash
python manage.py runserver
```

Access at: http://localhost:8000/

## Production Deployment

### Environment Variables

Create a `.env` file with:

```bash
SECRET_KEY=your-secret-key-here
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
DB_ENGINE=django.db.backends.postgresql
DB_NAME=pos_db
DB_USER=pos_user
DB_PASSWORD=your-secure-password
DB_HOST=db
DB_PORT=5432
```

### SSL/HTTPS Configuration

Update `nginx/nginx.conf` to add SSL certificates:

```nginx
server {
    listen 443 ssl http2;
    server_name yourdomain.com;
    
    ssl_certificate /path/to/cert.pem;
    ssl_certificate_key /path/to/key.pem;
    
    # ... rest of configuration
}
```

## Docker Commands Reference

### Start Services

```bash
docker-compose up -d
```

### Stop Services

```bash
docker-compose down
```

### View Logs

```bash
docker-compose logs -f
```

### Restart Service

```bash
docker-compose restart web
```

### Execute Commands in Container

```bash
docker-compose exec web python manage.py <command>
```

### Database Backup

```bash
docker-compose exec db pg_dump -U pos_user pos_db > backup.sql
```

### Database Restore

```bash
docker-compose exec -T db psql -U pos_user pos_db < backup.sql
```

## Troubleshooting

### Port Already in Use

If port 80 or 8000 is already in use, modify `docker-compose.yml`:

```yaml
nginx:
  ports:
    - "8080:80"  # Change to different port
```

### Permission Denied on entrypoint.sh

```bash
chmod +x docker-entrypoint.sh
```

### Database Connection Issues

Check if PostgreSQL is ready:

```bash
docker-compose logs db
```

### Static Files Not Loading

Collect static files:

```bash
docker-compose exec web python manage.py collectstatic --noinput
```

## Maintenance

### Update Dependencies

```bash
pip install -U -r requirements.txt
docker-compose up -d --build
```

### Run Migrations

```bash
docker-compose exec web python manage.py migrate
```

### Create Admin User

```bash
docker-compose exec web python manage.py createsuperuser
```

## Features Overview

### Dashboard
- Real-time metrics (Revenue, Orders, Customers)
- Interactive sales chart
- Percentage change indicators

### Modules
- **Sales**: Transaction management
- **Inventory**: Stock tracking with alerts
- **Customers**: Customer database
- **Accounting**: Financial records
- **Purchases**: Supplier management
- **HR**: Employee management
- **Payroll**: Payroll processing

### Admin Panel
Access comprehensive admin interface at `/admin/` to manage all data.

## Support

For issues or questions, refer to the main README.md or check Django documentation at https://docs.djangoproject.com/
