# 03 – Flask Webhook Implementation

## 1. Building the Flask Application

I developed a Python application using Flask. Its main responsibility is to receive webhook requests from GitHub and communicate with Jira.

I created two main endpoints:

- `/createJira` – Creates a Jira issue using manually supplied summary and description.
- `/github-webhook` – Receives GitHub webhook events and processes push events.

## 2. Creating Jira Issues Through Python

I created a function called `create_jira_issue()`.

This function reads the Jira configuration from environment variables and prepares a JSON payload containing:

- Jira project key
- Issue type
- Issue summary
- Issue description

It then sends a POST request to the Jira REST API using the Requests library and HTTP Basic Authentication.

## 3. Receiving GitHub Webhook Events

I created the `/github-webhook` endpoint to receive POST requests from GitHub.

Whenever a developer pushes code to the repository, GitHub sends a JSON payload containing information about the push event.

My Flask application extracts:

- Repository name
- Branch name
- Pusher name
- Commit messages

## 4. Validating Webhook Requests

I implemented HMAC SHA-256 signature validation.

GitHub sends a signature in the `X-Hub-Signature-256` request header. My Flask application calculates the expected signature using the configured webhook secret and compares both signatures.

If the signatures do not match, the application rejects the request with HTTP 401.

This prevents requests without a valid signature from being processed.

## 5. Creating a Jira Issue Automatically

After validating the request, my application checks the GitHub event type.

It processes push events and ignores other events, such as ping events.

For a valid push event, it creates a Jira issue summary using the repository and branch information. It also adds the pusher name and commit messages to the issue description.

Finally, it calls `create_jira_issue()` to send the details to Jira.

## 6. Starting the Application

I created a `start.sh` script to activate the virtual environment, load the required environment variables, and start the Flask application.

The application listens on port 5000.

**Result:** My Flask application was ready to receive GitHub push events, validate them, and create Jira issues automatically.
