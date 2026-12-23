# GitHub to Jira Integration Using Python and AWS

[![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-web%20framework-black?logo=flask)](https://flask.palletsprojects.com/)
[![AWS EC2](https://img.shields.io/badge/AWS-EC2-orange?logo=amazonaws&logoColor=white)](https://aws.amazon.com/ec2/)
[![GitHub Webhooks](https://img.shields.io/badge/GitHub-Webhooks-181717?logo=github)](https://docs.github.com/en/webhooks)
[![Jira](https://img.shields.io/badge/Jira-REST%20API-0052CC?logo=jira&logoColor=white)](https://developer.atlassian.com/cloud/jira/platform/rest/v3/)

## About this project

I built this project to automatically create a Jira task whenever I push code to GitHub.

Instead of manually creating a task after every push, I configured a GitHub webhook to send the push event to a Python Flask application running on an AWS EC2 Ubuntu instance. The application validates the request, reads the commit details, and creates a Jira issue through the Jira REST API.

## Contents

- [How the project works](#how-the-project-works)
- [Tools and technologies](#tools-and-technologies)
- [What I implemented](#what-i-implemented)
- [Run the project](#run-the-project)
- [Jira issue details](#jira-issue-details)
- [Repository structure](#repository-structure)
- [Security notes](#security-notes)
- [What I learned](#what-i-learned)
- [Implementation proof](#implementation-proof)
- [Implementation documentation](#implementation-documentation)

## How the project works

```text
Developer pushes code
        |
        v
GitHub push webhook
        |
        v
AWS EC2 (Ubuntu)
        |
        v
Python Flask application
        |
        |-- Verify GitHub HMAC SHA-256 signature
        |-- Read repository, branch, pusher and commit messages
        |
        v
Jira REST API
        |
        v
New Jira issue created
```

## Tools and technologies

| Tool | How I used it |
|---|---|
| AWS EC2 | Hosted the Flask application |
| Ubuntu | Operating system on the EC2 instance |
| Python | Wrote the integration logic |
| Flask | Created the webhook receiver |
| GitHub Webhooks | Sent push-event payloads to EC2 |
| Jira Cloud | Received automatically created tasks |
| Jira REST API | Created Jira issues through an HTTP POST request |
| Requests | Sent the API request to Jira |
| HMAC SHA-256 | Verified the GitHub webhook signature |

## What I implemented

1. Launched an Ubuntu EC2 instance and connected to it using SSH.
2. Installed Python and created a virtual environment.
3. Built a Flask application with a `/github-webhook` endpoint.
4. Configured Jira Cloud API authentication using an Atlassian email and API token.
5. Configured a GitHub webhook to send push events to the EC2 public endpoint.
6. Validated each webhook request using the `X-Hub-Signature-256` header and a shared secret.
7. Extracted the repository name, branch, pusher and commit messages from the push payload.
8. Sent those details to Jira using `POST /rest/api/3/issue`.
9. Tested the complete flow by pushing a commit and confirming that Jira issue **KAN-5** was created.

## Run the project

### 1. Install the system packages

On Ubuntu:

```bash
sudo apt update
sudo apt install python3 python3-venv python3-pip git -y
```

### 2. Clone the repository and create the virtual environment

```bash
git clone https://github.com/bhushansavanur03/github-jira-integration.git
cd github-jira-integration
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Configure environment variables

Copy the example file and edit it:

```bash
cp .env.example .env
nano .env
chmod 600 .env
```

Set your own Jira URL, Atlassian email, Jira API token, Jira project key and GitHub webhook secret. Do not commit `.env` or share its values.

### 4. Start the Flask application

```bash
./start.sh
```

The application listens on port **5000**. Configure the GitHub webhook payload URL as:

```text
http://<EC2-PUBLIC-IP>:5000/github-webhook
```

In GitHub, select JSON payloads and subscribe to push events. Use the same webhook secret in GitHub and the application's environment.

## Jira issue details

For each accepted push event, the application creates a Jira Task with:
- Summary containing the repository and branch.
- Description containing the repository, branch, pusher and commit messages.

The Jira issue type is currently configured as `Task` in the Python code.

## Repository structure

```text
github-jira-integration/
├── README.md
├── github-jira.py
├── requirements.txt
├── start.sh
├── .env.example
├── .gitignore
├── docs/
│   ├── 01-aws-ec2-setup.md
│   ├── 02-jira-configuration.md
│   ├── 03-flask-webhook-implementation.md
│   ├── 04-github-webhook-configuration.md
│   └── 05-testing-and-validation.md
└── screenshots/
    └── successful GitHub push delivery proof
```

## Security notes

- Keep Jira API tokens and webhook secrets in the local `.env` file. It is excluded by `.gitignore`.
- Use HTTPS for a publicly accessible webhook endpoint. The original learning setup used HTTP on port 5000; that is suitable only for a controlled demonstration, not production.
- Restrict inbound network access where possible. For production, run Flask behind a production WSGI server and a TLS-terminating reverse proxy.
- Rotate any credential that is accidentally exposed.

## What I learned

This project gave me hands-on practice with GitHub webhooks, Python Flask, REST API authentication, HMAC request verification, AWS EC2 hosting and automating Jira task creation.

## Implementation proof

The `screenshots/` folder contains the successful GitHub push delivery used to demonstrate the integration. Jira issue **KAN-5** was the result I verified in the Jira project.

## Implementation documentation

For the detailed setup and implementation process, see:

1. [AWS EC2 setup](docs/01-aws-ec2-setup.md)
2. [Jira configuration](docs/02-jira-configuration.md)
3. [Flask webhook implementation](docs/03-flask-webhook-implementation.md)
4. [GitHub webhook configuration](docs/04-github-webhook-configuration.md)
5. [Testing and validation](docs/05-testing-and-validation.md)
