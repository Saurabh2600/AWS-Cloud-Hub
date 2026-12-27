# AWS Hands-On Labs

Five AWS labs covering monitoring, serverless APIs, containers and infrastructure as code. Each one has an architecture diagram, the final result, step-by-step screenshots, security notes and cleanup.

*These are guided learning labs, not client or production projects.*

| # | Lab | AWS services | Skills |
|---|---|---|---|
| 1 | [EC2 CPU Monitoring with CloudWatch Alarms and SNS](01-ec2-cloudwatch-cpu-alarm/README.md) | EC2, CloudWatch, SNS, EC2 Instance Connect | Monitoring, alerting, Linux |
| 2 | [Serverless REST API with API Gateway and Lambda](02-api-gateway-lambda/README.md) | Lambda, API Gateway, IAM, CloudWatch Logs | Serverless, REST APIs, Node.js |
| 3 | [Build a Docker Image on EC2 and Push It to Amazon ECR](03-ecr-docker-image/README.md) | ECR, EC2, IAM, EC2 Instance Connect | Docker, image registry, troubleshooting |
| 4 | [Run a Container on Amazon ECS with AWS Fargate](04-ecs-fargate-httpd/README.md) | ECS, Fargate, VPC and security groups, IAM | Containers, networking, serverless compute |
| 5 | [Serverless API as Code with AWS SAM](05-sam-serverless-api/README.md) | SAM, CloudFormation, Lambda, API Gateway | Infrastructure as code, Python, local testing |

## How the labs connect

```mermaid
flowchart LR
    A["1. EC2 monitoring"] --> C["3. Docker image in ECR"]
    C --> D["4. Container on Fargate"]
    B["2. API in the console"] --> E["5. Same idea as code with SAM"]
```

## Repository structure

```text
aws-hands-on-labs/
├── README.md
├── .gitignore
├── 01-ec2-cloudwatch-cpu-alarm/
│   ├── README.md
│   └── screenshots/
├── 02-api-gateway-lambda/
│   ├── README.md
│   ├── src/index.mjs
│   └── screenshots/
├── 03-ecr-docker-image/
│   ├── README.md
│   ├── src/Dockerfile
│   └── screenshots/
├── 04-ecs-fargate-httpd/
│   ├── README.md
│   ├── src/task-definition.json
│   └── screenshots/
└── 05-sam-serverless-api/
    ├── README.md
    ├── src/  (template.yaml, hello_world/, events/)
    └── screenshots/
```

## What I would build next

One project that joins these skills: a small app in a container, deployed to Fargate behind a load balancer, created with infrastructure as code, monitored with CloudWatch alarms and released with GitHub Actions.
