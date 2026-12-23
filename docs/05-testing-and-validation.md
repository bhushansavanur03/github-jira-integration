# 05 – Testing and Validation

## 1. Testing Jira connectivity

Before connecting GitHub, I tested Jira API authentication and confirmed that my application could access the Jira project. I also used the `/createJira` endpoint to test issue creation directly.

## 2. Testing webhook connectivity

I configured the GitHub webhook to send JSON payloads to the EC2 Flask endpoint. I tested the webhook connection and corrected the configuration until the signed ping request was accepted. Ping events are acknowledged but are not converted into Jira issues.

## 3. Testing with a GitHub push

I made a test commit and pushed it to the `main` branch. GitHub sent a push-event payload to the Flask application.

## 4. Verifying Jira issue creation

The Flask application validated the webhook signature, extracted the repository, branch, pusher and commit-message details, and called the Jira REST API.

I checked the Jira DevOps project and confirmed that the issue was created.

**Verified Jira issue:** `KAN-5`

## 5. Final result

The GitHub-to-Jira flow was successfully tested: a push to GitHub triggered the webhook, the Flask application processed the event, and Jira created an issue automatically.

## 6. Implementation evidence

The `screenshots/` folder contains the successful GitHub push delivery screenshot used as proof of the integration.
