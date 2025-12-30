# Django POS & Payroll Management System

A modern, clean, and minimalist POS and Payroll management system built with Django.

## Features

### Dashboard
- 📊 Real-time metrics (Revenue, Orders, Customers)
- 📈 Sales visualization with Chart.js
- 💚 Percentage change indicators

### POS Modules
- 🛒 **Sales Management** - Create and track sales transactions
- 💰 **Accounting** - Financial transactions and reports
- 📦 **Purchase Management** - Handle purchase orders and suppliers
- 📊 **Inventory** - Stock tracking, movements, and alerts
- 👥 **Customer Management** - Customer profiles and history
- 👔 **HR** - Employee management and attendance

### Payroll Module
- 💵 **Payroll Processing** - Monthly payroll calculation
- 📄 **Reports** - Comprehensive payroll reports
- ⚙️ **Settings** - Configure tax rates and deductions

## Technology Stack

- **Backend**: Django 5.x
- **Database**: PostgreSQL 15 (SQLite for development)
- **Frontend**: Vanilla CSS with Chart.js
- **Deployment**: Docker + Docker Compose + Nginx + Gunicorn

## Quick Start

### Development (Local)

1. **Clone and setup**:
```bash
cd django_pos_system
cp .env.example .env
```

2. **Create virtual environment**:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**:
```bash
pip install -r requirements.txt
```

4. **Run migrations**:
```bash
python manage.py migrate
```

5. **Create superuser**:
```bash
python manage.py createsuperuser
```

6. **Run development server**:
```bash
python manage.py runserver
```

7. **Access the application**:
- Dashboard: http://localhost:8000/
- Admin Panel: http://localhost:8000/admin/

### Production (Docker)

1. **Build and run with Docker Compose**:
```bash
docker-compose up -d --build
```

2. **Create superuser**:
```bash
docker-compose exec web python manage.py createsuperuser
```

3. **Access the application**:
- Application: http://localhost/
- Admin Panel: http://localhost/admin/

## Project Structure

```
django_pos_system/
├── pos_system/          # Main project settings
├── dashboard/           # Dashboard app
├── sales/              # Sales module
├── accounting/         # Accounting module
├── purchases/          # Purchase management
├── inventory/          # Inventory & stock management
├── customers/          # Customer management
├── hr/                 # HR & employee management
├── payroll/            # Payroll processing
├── static/             # Static files (CSS, JS, images)
├── templates/          # Global templates
├── Dockerfile          # Docker configuration
├── docker-compose.yml  # Docker Compose orchestration
└── requirements.txt    # Python dependencies
```

## License

MIT License
