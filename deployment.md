# StudyCloud — AWS Deployment

## Overview
StudyCloud is a cloud-based study planner and task management system supporting student registration, authentication, courses, assignments, progress tracking, study material uploads/downloads and deadline notifications.

## Deployed architecture
The application was deployed manually in AWS Europe (Ireland), `eu-west-1`.

| Service | Implementation |
|---|---|
| VPC | StudyCloud-vpc, 10.0.0.0/16 |
| Frontend | Amazon Linux 2023 EC2, Nginx, HTML/CSS/JavaScript |
| Backend | Amazon Linux 2023 EC2, Python 3.12, Flask, Gunicorn, systemd |
| ALB | StudyCloud-ALB; HTTP 80; default frontend and /api/* backend routing |
| Auto Scaling | StudyCloud-Frontend-ASG; minimum 1, desired baseline 1, maximum 2 |
| Database | Private Amazon RDS MySQL, studycloud-db |
| Storage | Private Amazon S3 bucket, configured through S3_BUCKET |
| IAM | EC2 instance role for S3 access and Systems Manager |
| Lambda | StudyCloud-HealthCheck; frontend and backend HTTP checks |
| CloudWatch | Lambda execution and health-check logs |

## Validation
All ten manual functional tests passed: website loading, registration, login, course creation, assignment/task creation, progress updates, material upload, material download, deadline notifications and logout. Manual desired-capacity changes demonstrated scale-out from one to two frontend instances and scale-in to one. This does not independently establish CPU-triggered scaling under load. CloudWatch logs showed HTTP 200 for both frontend and backend. The application was checked again the following day and remained operational.

## Source control
Deployment-specific code was pushed to the `aws-deployment` branch. See [the detailed deployment guide](cloud/DEPLOYMENT.md) for configuration and verification steps.

## Limitations
This is an academic demonstration, not a production-hardened deployment. HTTP is used instead of HTTPS; the backend and database are single-instance services; developer IAM MFA remains deferred. Docker and Terraform files are retained as alternative/earlier configuration and were not used for this deployment. Never apply the existing Terraform configuration without reconciling it with the live infrastructure. No credentials or private keys belong in Git.
