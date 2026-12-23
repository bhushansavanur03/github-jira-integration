# 02 – Jira Cloud Configuration

## 1. Creating the Jira Project

I created a Jira Cloud project named **DevOps Integration** to manage tasks generated from GitHub events.

I used the project key `KAN` to identify the project.

## 2. Creating an API Token

To allow my Python application to communicate with Jira, I generated a Jira API token from my Atlassian account.

I used the following details in my application:

- Jira URL
- Atlassian account email
- Jira API token
- Jira project key

I stored these values as environment variables instead of hardcoding credentials in the Python application.

## 3. Understanding Jira REST API

I used the Jira REST API endpoint to create issues programmatically.

```text
POST /rest/api/3/issue
```

The API accepts issue details in JSON format, including:

- Project key
- Issue type
- Summary
- Description

## 4. Authentication

I used HTTP Basic Authentication with my Atlassian email address and API token.

The Python Requests library sends the authenticated HTTP request to Jira.

## 5. Verifying Jira Connectivity

Before integrating GitHub, I tested the Jira API authentication and project access.

The API returned HTTP 200 when I checked my account details, confirming that authentication was successful.

I also verified access to my Jira project using its project key.

**Result:** Jira Cloud was configured and ready to receive issues from my Python Flask application.
