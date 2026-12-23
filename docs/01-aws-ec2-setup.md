# 01 – AWS EC2 and Python Environment Setup

## 1. Creating the EC2 Instance

I used AWS EC2 to host my Python Flask application so that GitHub could send webhook requests to it over the internet.

I launched an Ubuntu EC2 instance and used SSH to connect to it.

## 2. Connecting to Ubuntu

After launching the instance, I connected to it through SSH using my EC2 key pair.

```bash
ssh -i your-key.pem ubuntu@your-ec2-public-ip
```

## 3. Installing Python and Required Tools

I checked the Python and pip versions and installed the required packages.

```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv -y
```

## 4. Creating the Project Directory

I created a separate directory for the GitHub-Jira integration project.

```bash
mkdir ~/github-jira-integration
cd ~/github-jira-integration
```

## 5. Creating a Python Virtual Environment

I created a virtual environment to keep the project's Python dependencies separate from the system Python packages.

```bash
python3 -m venv venv
source venv/bin/activate
```

## 6. Installing Python Dependencies

I installed Flask to build the webhook receiver and Requests to communicate with the Jira REST API.

```bash
pip install Flask requests
```

I maintained the required dependencies in `requirements.txt` so that the environment can be recreated later.

## 7. Hosting the Application

I configured the Flask application to listen on port 5000 and on all network interfaces.

```python
app.run(host='0.0.0.0', port=5000)
```

I also configured the EC2 security group to allow inbound TCP traffic on port 5000 for testing the GitHub webhook connection.

**Result:** The Ubuntu EC2 instance was ready to host the Flask application and receive GitHub webhook requests.
