# github-jira-integration

# GitHub to Jira Integration Using Python and AWS

## 1. About the Project

In this project, I automated the process of creating Jira tasks whenever I push code changes to my GitHub repository.

Normally, a developer has to manually create a Jira task to track development activities. I wanted to automate this process.

So, I used a GitHub webhook to send push-event information to a Python application running on an AWS EC2 instance. This application receives the event and automatically creates a Jira issue using the Jira REST API.

## 2. How I Built This Project

1. First, I created an Ubuntu EC2 instance in AWS to host my Python application.
2. I installed Python, created a virtual environment, and installed Flask and Requests.
3. I created a Jira Cloud project and generated an API token to allow my Python application to communicate with Jira.
4. I developed a Flask application that listens for incoming GitHub webhook requests.
5. I configured a webhook in my GitHub repository to send notifications whenever I push code.
6. When GitHub sends a push event, my Flask application receives the repository name, branch name, pusher details, and commit messages.
7. I used the Jira REST API to send this information to Jira and create a new issue automatically.
8. I also implemented HMAC SHA-256 signature validation to verify that incoming webhook requests are genuine.

## 3. Project Architecture

Here is how the complete process works:

**Developer pushes code → GitHub webhook triggers → AWS EC2 receives the request → Flask processes the event → Jira REST API is called → Jira issue is created.**

## 4. Technologies I Used

- AWS EC2 – To host my Python application.
- Ubuntu – Operating system on EC2.
- Python – To write the integration logic.
- Flask – To receive GitHub webhook requests.
- GitHub Webhooks – To trigger the application whenever code is pushed.
- Jira Cloud – To manage development tasks.
- Jira REST API – To create Jira issues programmatically.
- Requests – To communicate with the Jira API.
- HMAC SHA-256 – To validate webhook requests.

## 5. Testing and Result

After completing the configuration, I tested the integration by making a commit and pushing it to my GitHub repository.

GitHub triggered the webhook, my Flask application received the push event, and a new Jira issue was created automatically.

I verified the result in my Jira project. The created issue was **KAN-5**.

This confirmed that the GitHub-to-Jira integration was working successfully.

## 6. What I Learned

Through this project, I learned how to:

- Configure and work with GitHub webhooks.
- Build a Python Flask application.
- Integrate two different platforms using REST APIs.
- Deploy and run a Python application on AWS EC2.
- Validate webhook requests using HMAC signatures.
- Automate development task tracking.

## 7. Proof of Implementation

The screenshots folder contains the successful GitHub push webhook delivery as proof of the integration.
