# DevOps Demo App

A Flask login app, containerised with Docker and deployed on AWS EC2 with HTTPS.

**Live:** https://abhisek-devops.duckdns.org (online only while the server is running)

## Architecture

```mermaid
flowchart LR
    dev[Developer Mac] -->|git push| gh[GitHub]
    jen[Jenkins in Docker] -->|SSH deploy| ec2
    gh -->|git pull| ec2
    user[Browser] -->|HTTPS 443| caddy
    subgraph ec2[AWS EC2, Amazon Linux 2023]
        caddy[Caddy] -->|port 5000| app[Gunicorn + Flask]
        app -->|port 5432| db[(PostgreSQL 17)]
    end
```

## Tech stack

| Area | Tools |
|---|---|
| App | Python, Flask, Gunicorn, HTML, CSS, JavaScript |
| Database | PostgreSQL 17 |
| Containers | Docker |
| CI/CD | Jenkins |
| Automation | Ansible |
| Cloud | AWS EC2 |
| HTTPS | Caddy, DuckDNS |

## Features

- Login page showing my DevOps tools, and a welcome page after login
- Passwords stored as hashes, never as plain text
- Tests run before a new container replaces the old one
- Database backups with `pg_dump`
- Only ports 80 and 443 are public; SSH is limited to my IP

## How deployment works

1. I push code to GitHub.
2. I run the Jenkins pipeline.
3. Jenkins connects to EC2 over SSH, pulls the code and builds the image.
4. Tests run inside the new image. If they fail, the old container keeps running.
5. The app container is replaced. Caddy and PostgreSQL keep running.

An Ansible playbook (kept outside this repository) is an alternative way to deploy.

## Useful commands (on the server)

```bash
# Create a user or reset a password
sudo docker exec -it hello flask --app app add-user <username>

# Run the tests
sudo docker run --rm -e SECRET_KEY=test hello-python:latest python -m unittest -v test_app

# Back up the database
sudo docker exec db pg_dump -U postgres -d postgres > backup.sql

# Check logs
sudo docker logs hello
sudo docker logs caddy
```

## Configuration

Secrets live in `db.env` on the server and are not committed to Git. It sets
`POSTGRES_PASSWORD`, `PGPASSWORD`, `PGHOST`, `PGUSER`, `PGDATABASE` and `SECRET_KEY`.

## Kubernetes

`deployment.yaml` is from earlier practice on minikube and is not used by the EC2 deployment.

## Planned improvements

- Store backups in Amazon S3
- Push images to Amazon ECR
- Create the infrastructure with Terraform
- Deploy to Kubernetes
