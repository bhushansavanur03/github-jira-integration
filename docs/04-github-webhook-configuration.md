# 04 – GitHub Webhook Configuration

## 1. Creating the GitHub Repository

I created a GitHub repository named `github-jira-integration` to maintain the source code of my project.

I pushed my Flask application and related project files to the repository.

## 2. Configuring the Webhook

I opened the repository settings and created a new webhook.

I configured the following details:

- **Payload URL:** My EC2 public IP with the `/github-webhook` endpoint.
- **Content type:** `application/json`
- **Secret:** A webhook secret configured on both GitHub and the EC2 application.
- **Events:** Just the push event.
- **Active:** Enabled.

## 3. Understanding the Webhook Flow

Whenever I push a commit to the GitHub repository, GitHub automatically sends an HTTP POST request to my Flask application running on EC2.

The request contains information about the repository, branch, pusher, and commits.

## 4. Webhook Signature Validation

I configured the same secret in GitHub and the Flask application.

My application uses this secret to verify the HMAC SHA-256 signature received in the webhook request.

Only requests with a valid signature are processed.

## 5. Handling GitHub Events

My application checks the `X-GitHub-Event` header.

- For a `push` event, it extracts the commit information and creates a Jira issue.
- For other events, it returns an ignored-event response.

**Result:** GitHub was successfully connected to my Flask application, and push events could reach the EC2 instance.
