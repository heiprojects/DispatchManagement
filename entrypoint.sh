#!/bin/bash

echo "Running makemigrations and migrating the Database at startup of the project"

# Run makemigrations before migrate
while ! yes | python manage.py makemigrations app 2>&1; do
   echo "Makemigrations in progress..."
   sleep 3
done

# Run migrate after makemigrations
while ! python manage.py migrate 2>&1; do
   echo "Migration in progress..."
   sleep 3
done

echo "Django Docker is fully configured successfully."

exec "$@"
