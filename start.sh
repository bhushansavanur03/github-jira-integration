#!/usr/bin/env bash
set -euo pipefail

PROJECT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
cd "$PROJECT_DIR"

# Load local configuration when .env exists.
if [[ -f .env ]]; then
    set -a
    source .env
    set +a
fi

# Prompt for any values not supplied in the environment or .env file.
: "${JIRA_URL:=$(read -r -p 'Jira URL: ' value; printf '%s' "$value")}"
: "${JIRA_EMAIL:=$(read -r -p 'Jira account email: ' value; printf '%s' "$value")}"
: "${JIRA_PROJECT_KEY:=$(read -r -p 'Jira project key: ' value; printf '%s' "$value")}"

if [[ -z "${JIRA_API_TOKEN:-}" ]]; then
    read -r -s -p "Jira API token: " JIRA_API_TOKEN
    echo
    export JIRA_API_TOKEN
fi

if [[ -z "${GITHUB_WEBHOOK_SECRET:-}" ]]; then
    read -r -s -p "GitHub webhook secret: " GITHUB_WEBHOOK_SECRET
    echo
    export GITHUB_WEBHOOK_SECRET
fi

export JIRA_URL JIRA_EMAIL JIRA_PROJECT_KEY GITHUB_WEBHOOK_SECRET

if [[ ! -d venv ]]; then
    python3 -m venv venv
fi

source venv/bin/activate
pip install -r requirements.txt

exec python github-jira.py
