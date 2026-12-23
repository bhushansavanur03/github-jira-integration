# 03 – Flask Webhook Implementation

## 1. Building the Flask application

I used Flask to build a small Python web application that receives GitHub webhook requests and communicates with Jira.

The application exposes two POST endpoints:

- `/createJira` – Creates a Jira issue from a supplied summary and description. This was useful for testing Jira connectivity.
- `/github-webhook` – Receives GitHub webhook events and processes push events.

## 2. Creating a Jira issue

I created a reusable function named `create_jira_issue()`.

It reads the Jira URL, account email, API token and project key from environment variables. It then builds the Jira issue payload with the project, issue type, summary and description.

The function sends an authenticated POST request to:

```text
/rest/api/3/issue
```

I used the Requests library with HTTP Basic Authentication, passing my Atlassian email and API token. The request has a timeout, and connection failures are returned as a gateway error instead of leaving the request hanging.

## 3. Receiving GitHub push events

The `/github-webhook` route receives POST requests from GitHub. For a push event, my application reads:

- Repository name
- Branch name
- Pusher name
- Commit messages

It uses this information to build the Jira issue summary and description.

## 4. Verifying the webhook signature

I used HMAC SHA-256 to check that the request was signed with the shared webhook secret.

GitHub sends the signature in the `X-Hub-Signature-256` header. My application calculates the expected signature from the raw request body and compares the two values using `hmac.compare_digest()`.

If the signature is missing or invalid, the request is rejected with HTTP 401. If the webhook secret is not configured, the application returns an error rather than accepting the request.

## 5. Handling event types

The application checks the `X-GitHub-Event` header.

- A `push` event is processed and sent to Jira.
- Other event types, such as `ping`, are acknowledged and ignored.

## 6. Starting the application

I use `start.sh` to load local configuration, activate the virtual environment, install the listed dependencies and start the Flask application.

Configuration is kept outside the Python source code. I use `.env.example` as a template and keep my real `.env` file out of Git.

**Result:** The Flask application receives GitHub push events, verifies their signatures, extracts commit details and requests Jira to create an issue.
