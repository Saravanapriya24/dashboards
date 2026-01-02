# Database Connection Profiles

This IT Dashboard application supports multiple database connection profiles for different environments.

## Available Profiles

### Development Profile
- **Type**: SQLite
- **Database**: `database/data.db`
- **Status**: Active (default)

### Production Profile
- **Type**: MSSQL
- **Server**: localhost
- **Database**: itdashboard
- **Status**: Configured but not active

## Managing Profiles

Use the `manage_profiles.py` script to manage connection profiles:

```bash
# List all profiles
python manage_profiles.py list

# Switch to production profile
python manage_profiles.py switch production

# Test current profile connection
python manage_profiles.py test

# Test specific profile
python manage_profiles.py test production
```

## Configuration

Profiles are defined in `config.py`. To add a new profile:

1. Add it to the `DATABASE_PROFILES` dictionary
2. Set the `ACTIVE_PROFILE` variable to switch profiles

## Database Setup

For SQLite (development):
- Database file: `database/data.db`
- Schema: `database/data.sql`

For MSSQL (production):
- Requires SQL Server installation
- Update connection details in `config.py`
- Run schema migration scripts

## Switching Profiles

When switching profiles, restart the Flask application:

```bash
# Switch to production
python manage_profiles.py switch production

# Restart Flask app
python backend/app.py
```