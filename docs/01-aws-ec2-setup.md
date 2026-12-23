# 01 – AWS EC2 and Python Environment Setup

## 1. Creating the EC2 instance

I used AWS EC2 to host my Python Flask application so GitHub could send webhook requests to it over the internet. I launched an Ubuntu instance and connected to it using SSH.

## 2. Connecting to Ubuntu

I connected to the instance using my EC2 key pair:

```bash
ssh -i your-key.pem ubuntu@your-ec2-public-ip
```

## 3. Installing Python

I updated Ubuntu and installed Python, pip, the virtual-environment module and Git:

```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv git -y
```

## 4. Creating the project directory

```bash
mkdir ~/github-jira-integration
cd ~/github-jira-integration
```

## 5. Creating the virtual environment

I used a Python virtual environment to keep this project's packages separate from system Python:

```bash
python3 -m venv venv
source venv/bin/activate
```

## 6. Installing project dependencies

I installed the packages listed in the repository's `requirements.txt`:

```bash
pip install -r requirements.txt
```

## 7. Allowing webhook traffic

I configured the EC2 security group to allow inbound TCP traffic on port 5000 so GitHub could reach the Flask endpoint during this demonstration.

The application binds to all network interfaces on port 5000:

```python
app.run(host="0.0.0.0", port=5000)
```

**Result:** The Ubuntu EC2 instance and Python environment were ready to run the webhook receiver.

**Security note:** The original demonstration endpoint used HTTP on port 5000. For a production deployment, I would put the application behind HTTPS, use a production WSGI server and restrict inbound network access.
