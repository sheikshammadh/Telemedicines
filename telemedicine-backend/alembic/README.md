# Alembic Database Migrations for Telemedicine Backend

This directory contains the configuration and scripts for managing database migrations using Alembic in the Telemedicine backend project.

## Getting Started

To manage database migrations, ensure you have Alembic installed. You can install it using pip:

```
pip install alembic
```

## Configuration

The Alembic configuration file is located at `alembic.ini`. This file contains the database connection settings and other configurations necessary for running migrations.

## Creating Migrations

To create a new migration, use the following command:

```
alembic revision --autogenerate -m "Your migration message"
```

This will generate a new migration script in the `versions` directory.

## Applying Migrations

To apply the migrations to your database, run:

```
alembic upgrade head
```

This command will apply all pending migrations to the latest version.

## Downgrading Migrations

If you need to revert to a previous migration, you can use:

```
alembic downgrade <revision>
```

Replace `<revision>` with the specific revision identifier you want to downgrade to.

## Viewing Migration History

To view the history of migrations, you can run:

```
alembic history
```

This will display a list of all migrations that have been applied.

## Conclusion

Using Alembic for database migrations helps maintain the integrity of your database schema as your application evolves. Make sure to create migrations whenever you make changes to your database models.