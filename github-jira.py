import os
import hmac
import hashlib

import requests
from requests.auth import HTTPBasicAuth
from flask import Flask, request, jsonify

app = Flask(__name__)


def create_jira_issue(summary, description):
    jira_url = os.environ.get("JIRA_URL")
    jira_email = os.environ.get("JIRA_EMAIL")
    api_token = os.environ.get("JIRA_API_TOKEN")
    project_key = os.environ.get("JIRA_PROJECT_KEY")

    if not all([jira_url, jira_email, api_token, project_key]):
        return {"error": "Jira configuration is incomplete"}, 500

    url = f"{jira_url.rstrip('/')}/rest/api/3/issue"

    payload = {
        "fields": {
            "project": {"key": project_key},
            "issuetype": {"name": "Task"},
            "summary": summary,
            "description": {
                "type": "doc",
                "version": 1,
                "content": [{
                    "type": "paragraph",
                    "content": [{
                        "type": "text",
                        "text": description
                    }]
                }]
            }
        }
    }

    try:
        response = requests.post(
            url,
            json=payload,
            headers={
                "Accept": "application/json",
                "Content-Type": "application/json"
            },
            auth=HTTPBasicAuth(jira_email, api_token),
            timeout=30
        )
    except requests.RequestException:
        app.logger.exception("Unable to reach the Jira API")
        return {"error": "Unable to reach Jira API"}, 502

    try:
        result = response.json()
    except ValueError:
        result = {"error": response.text or "Jira returned an empty response"}

    return result, response.status_code


@app.route("/createJira", methods=["POST"])
def create_jira():
    data = request.get_json(silent=True) or {}

    summary = data.get("summary", "Main order flow broken")
    description = data.get(
        "description",
        "Order entry fails when selecting supplier."
    )

    result, status = create_jira_issue(summary, description)
    return jsonify(result), status


@app.route("/github-webhook", methods=["POST"])
def github_webhook():
    secret = os.environ.get("GITHUB_WEBHOOK_SECRET")

    if not secret:
        app.logger.error("GitHub webhook secret is not configured")
        return jsonify({"error": "Webhook secret is not configured"}), 500

    signature = request.headers.get("X-Hub-Signature-256", "")
    expected_signature = "sha256=" + hmac.new(
        secret.encode("utf-8"),
        request.get_data(),
        hashlib.sha256
    ).hexdigest()

    if not hmac.compare_digest(signature, expected_signature):
        return jsonify({"error": "Invalid webhook signature"}), 401

    event = request.headers.get("X-GitHub-Event")

    if event != "push":
        return jsonify({"message": "Event ignored"}), 200

    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON payload"}), 400

    repository = data.get("repository", {}).get("full_name", "Unknown repository")
    branch = data.get("ref", "Unknown branch").split("/")[-1]
    pusher = data.get("pusher", {}).get("name", "Unknown user")

    commits = data.get("commits", [])
    commit_messages = "\n".join(
        commit.get("message", "") for commit in commits
    ) or "No commit messages provided"

    summary = f"GitHub push: {repository} ({branch})"
    description = (
        f"Repository: {repository}\n"
        f"Branch: {branch}\n"
        f"Pusher: {pusher}\n"
        f"Commit messages:\n{commit_messages}"
    )

    result, status = create_jira_issue(summary, description)
    return jsonify(result), status


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
