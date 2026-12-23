#!/bin/bash

cd ~/github-jira-integration
source venv/bin/activate

export JIRA_URL="https://bhushansavanur6.atlassian.net"
export JIRA_EMAIL="bhushansavanur6@gmail.com"
export JIRA_PROJECT_KEY="KAN"

read -s -p "Jira API token: " JIRA_API_TOKEN
echo
export JIRA_API_TOKEN

read -s -p "GitHub webhook secret: " GITHUB_WEBHOOK_SECRET
echo
export GITHUB_WEBHOOK_SECRET

exec python github-jira.py

