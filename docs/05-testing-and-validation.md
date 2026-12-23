# 05 – Testing and Validation

## 1. Testing the Jira API

Before connecting GitHub, I tested Jira API authentication and verified that my Python application could communicate with my Jira project.

I also tested the `/createJira` endpoint to confirm that the application could create a Jira issue.

## 2. Testing GitHub Webhook Connectivity

I configured the GitHub webhook and tested the connection with my Flask application.

I verified that GitHub could reach the EC2 instance and that the application could validate the webhook signature.

## 3. Testing with a GitHub Push

After configuring the integration, I created a test commit in my GitHub repository and pushed it to the `main` branch.

GitHub automatically triggered the webhook and sent the push-event payload to my Flask application.

## 4. Verifying Jira Issue Creation

My Flask application processed the incoming event and extracted the repository, branch, pusher, and commit-message details.

It then called the Jira REST API to create a new issue.

I checked my Jira DevOps project and confirmed that the issue was created successfully.

**Created Jira Issue:** `KAN-5`

## 5. Final Result

The complete GitHub-to-Jira automation was successfully implemented and tested.

Whenever a valid push event is received from GitHub, my Flask application processes the event and creates a corresponding Jira issue automatically.

## 6. Implementation Evidence

The `screenshots/` folder contains the successful GitHub push webhook delivery screenshot used as proof of the integration.
