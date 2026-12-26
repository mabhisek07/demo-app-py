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
    ec2 <-->|push and pull images| ecr[Amazon ECR]
    ec2 -->|database backups| s3[Amazon S3]
```

## Tech stack

| Area | Tools |
|---|---|
| App | Python, Flask, Gunicorn, HTML, CSS, JavaScript |
| Database | PostgreSQL 17 |
| Containers | Docker, Kubernetes (minikube) |
| CI/CD | Jenkins |
| Automation | Ansible |
| Cloud | AWS EC2, ECR, S3, IAM |
| HTTPS | Caddy, DuckDNS |

## Features

- Login page showing DevOps tools, and a welcome page after login
- Passwords stored as hashes, never as plain text
- Tests run before a new container replaces the old one
- Images tagged with the Git commit ID and stored in Amazon ECR
- Database backups with `pg_dump`, uploaded to Amazon S3
- EC2 accesses ECR and S3 through an IAM role, with no stored access keys
- Only ports 80 and 443 are public; SSH is limited to my IP

## How deployment works

1. I push code to GitHub.
2. The Jenkins pipeline connects to EC2 over SSH and pulls the code.
3. It builds the image and runs the tests. If they fail, the old container keeps running.
4. The image is pushed to Amazon ECR and the app container is replaced with it.

## Run on Kubernetes (minikube)

This setup has its own database, separate from the one on EC2.

```bash
minikube start

PW=$(openssl rand -hex 16)
kubectl create secret generic db-secret \
  --from-literal=POSTGRES_PASSWORD=$PW --from-literal=PGPASSWORD=$PW \
  --from-literal=PGHOST=db --from-literal=PGUSER=postgres \
  --from-literal=PGDATABASE=postgres \
  --from-literal=SECRET_KEY=$(openssl rand -hex 32)

minikube image build -t hello-python:2.0 .
kubectl apply -f postgres.yaml
kubectl apply -f deployment.yaml
kubectl rollout status deployment/hello-python

kubectl exec -it deploy/hello-python -- flask --app app add-user <username>
minikube service hello-python --url
```

## Useful commands (on EC2)

```bash
# Create a user or reset a password
sudo docker exec -it hello flask --app app add-user <username>

# Back up the database and upload it to S3
sudo ~/backup.sh

# Check logs
sudo docker logs hello
sudo docker logs caddy
```

## Configuration

Secrets are not committed to Git. On EC2 they are kept in `db.env`; on Kubernetes,
in the `db-secret` Secret.

## Planned improvements

- Fix the findings from the ECR image scan
- Create the infrastructure with Terraform
