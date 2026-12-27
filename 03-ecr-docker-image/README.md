# Build a Docker Image on EC2 and Push It to Amazon ECR

> A Docker image built on EC2 and stored in a private AWS container registry.

*Guided hands-on lab built for learning. It is not client work or a production system.*

## Architecture

```mermaid
flowchart LR
    U["Engineer"] -->|"EC2 Instance Connect"| EC2
    subgraph AWS["AWS Cloud - us-east-1"]
        subgraph EC2["EC2 build server"]
            D["Dockerfile"] -->|"docker build"| I["Local image"]
        end
        I -->|"docker push"| ECR["Amazon ECR<br/>private repository"]
        IAM["IAM credentials"] -.->|"Login token"| EC2
    end
    ECR -.->|"Can be used by"| ECS["ECS / Fargate / EKS"]
```

## Final result

The `latest` image was pushed to the private ECR repository. It is 205 MB locally and 90.16 MB compressed in ECR.

<img src="screenshots/46-image-in-ecr.jpg" alt="The latest image is in the private repository (90.16 MB compressed)." width="850">

## Objective

Package a simple Apache web page as a Docker image on an EC2 instance and store it in a private Amazon ECR repository, ready for services such as ECS, Fargate or EKS.

## Example use case

*Illustrative scenario, not a real client or project.*

A development team shares its web app by copying files between servers, and versions often do not match. By packaging the app as a Docker image and storing it in a private registry, every environment can run exactly the same version.

## AWS services used

| Service | What it does here |
|---|---|
| Amazon ECR | Private Docker image registry |
| Amazon EC2 | Build server running Docker |
| AWS IAM | Credentials used to log in to ECR |
| EC2 Instance Connect | Browser-based SSH access |

## Prerequisites

- An AWS account with permission to use ECR, EC2 and IAM
- Basic Linux and Docker knowledge
- AWS CLI v2 (already included in Amazon Linux 2023)

## Step-by-step guide

52 screenshots in 7 stages. Select a stage to open it. Dark boxes hide account details and resource names.

<details>
<summary><b>Stage 1: Create the private ECR repository</b> (steps 1–6)</summary>

**Step 1.** Opened the AWS console in `us-east-1`.

<img src="screenshots/01-console-home.jpg" alt="Opened the AWS console in us-east-1." width="850">

**Step 2.** Searched for ECR and opened Elastic Container Registry.

<img src="screenshots/02-search-ecr.jpg" alt="Searched for ECR and opened Elastic Container Registry." width="850">

**Step 3.** Selected **Create** to add a repository.

<img src="screenshots/03-ecr-landing-page.jpg" alt="Selected Create to add a repository." width="850">

**Step 4.** Named the private repository and kept image tags mutable.

<img src="screenshots/04-repository-name-mutability.jpg" alt="Named the private repository and kept image tags mutable." width="850">

**Step 5.** Kept AES-256 encryption at rest. This cannot be changed later.

<img src="screenshots/05-repository-encryption.jpg" alt="Kept AES-256 encryption at rest. This cannot be changed later." width="850">

**Step 6.** The private repository was created.

<img src="screenshots/06-repository-created.jpg" alt="The private repository was created." width="850">

</details>

<details>
<summary><b>Stage 2: Launch an EC2 build server</b> (steps 7–16)</summary>

**Step 7.** Searched for EC2 and opened it.

<img src="screenshots/07-search-ec2.jpg" alt="Searched for EC2 and opened it." width="850">

**Step 8.** Selected **Launch instance** from the EC2 dashboard.

<img src="screenshots/08-ec2-dashboard.jpg" alt="Selected Launch instance from the EC2 dashboard." width="850">

**Step 9.** Named the instance `Demo`.

<img src="screenshots/09-instance-name.jpg" alt="Named the instance Demo." width="850">

**Step 10.** Selected the Amazon Linux 2023 AMI.

<img src="screenshots/10-amazon-linux-ami.jpg" alt="Selected the Amazon Linux 2023 AMI." width="850">

**Step 11.** Selected `t2.micro` and an existing key pair.

<img src="screenshots/11-instance-type-key-pair.jpg" alt="Selected t2.micro and an existing key pair." width="850">

**Step 12.** Allowed SSH and HTTP. SSH was open to `0.0.0.0/0`; see Security choices.

<img src="screenshots/12-network-settings.jpg" alt="Allowed SSH and HTTP. SSH was open to 0.0.0.0/0; see Security choices." width="850">

**Step 13.** AWS confirmed the instance launch.

<img src="screenshots/13-launch-success.jpg" alt="AWS confirmed the instance launch." width="850">

**Step 14.** Instance is running while status checks initialise.

<img src="screenshots/14-instance-initializing.jpg" alt="Instance is running while status checks initialise." width="850">

**Step 15.** Status checks passed (2/2).

<img src="screenshots/15-instance-ready.jpg" alt="Status checks passed (2/2)." width="850">

**Step 16.** Connected with EC2 Instance Connect as `ec2-user`.

<img src="screenshots/16-connect-to-instance.jpg" alt="Connected with EC2 Instance Connect as ec2-user." width="850">

</details>

<details>
<summary><b>Stage 3: Set up AWS CLI credentials</b> (steps 17–24)</summary>

**Step 17.** Opened the account menu to reach **Security credentials**.

<img src="screenshots/17-account-menu.jpg" alt="Opened the account menu to reach Security credentials." width="850">

**Step 18.** Opened the security credentials page (signed in as root).

<img src="screenshots/18-security-credentials-page.jpg" alt="Opened the security credentials page (signed in as root)." width="850">

**Step 19.** Selected **Create access key**.

<img src="screenshots/19-create-access-key.jpg" alt="Selected Create access key." width="850">

**Step 20.** AWS warns against root access keys. Used here only for a short lab; an IAM role is the right choice.

<img src="screenshots/20-root-key-warning.jpg" alt="AWS warns against root access keys. Used here only for a short lab; an IAM role is the right choice." width="850">

**Step 21.** The access key was created. Values are hidden.

<img src="screenshots/21-access-key-created.jpg" alt="The access key was created. Values are hidden." width="850">

**Step 22.** The key file was downloaded. It must never be committed to Git.

<img src="screenshots/22-access-key-file-downloaded.jpg" alt="The key file was downloaded. It must never be committed to Git." width="850">

**Step 23.** Ran `aws configure` as `ec2-user`. Keys are hidden.

<img src="screenshots/23-aws-configure-ec2-user.jpg" alt="Ran aws configure as ec2-user. Keys are hidden." width="850">

**Step 24.** Switched to the Linux root shell with `sudo -i`.

<img src="screenshots/24-switch-to-root-shell.jpg" alt="Switched to the Linux root shell with sudo -i." width="850">

</details>

<details>
<summary><b>Stage 4: Install and start Docker</b> (steps 25–30)</summary>

**Step 25.** Updated the system packages.

<img src="screenshots/25-yum-update.jpg" alt="Updated the system packages." width="850">

**Step 26.** Started the Docker install and reviewed the 10 packages.

<img src="screenshots/26-docker-install-prompt.jpg" alt="Started the Docker install and reviewed the 10 packages." width="850">

**Step 27.** Confirmed the installation with `y`.

<img src="screenshots/27-docker-install-confirm.jpg" alt="Confirmed the installation with y." width="850">

**Step 28.** Docker and its dependencies were installed.

<img src="screenshots/28-docker-install-complete.jpg" alt="Docker and its dependencies were installed." width="850">

**Step 29.** Started and enabled Docker; the service is active.

<img src="screenshots/29-docker-service-running.jpg" alt="Started and enabled Docker; the service is active." width="850">

**Step 30.** Verified the version: Docker 25.0.8.

<img src="screenshots/30-docker-version.jpg" alt="Verified the version: Docker 25.0.8." width="850">

</details>

<details>
<summary><b>Stage 5: Build the Docker image</b> (steps 31–35)</summary>

**Step 31.** Downloaded the sample Dockerfile.

<img src="screenshots/31-download-dockerfile.jpg" alt="Downloaded the sample Dockerfile." width="850">

**Step 32.** Reviewed the Dockerfile: Ubuntu, Apache and a "Hello World!" page.

<img src="screenshots/32-view-dockerfile.jpg" alt="Reviewed the Dockerfile: Ubuntu, Apache and a 'Hello World!' page." width="850">

**Step 33.** Built the image; Docker pulls the base image and runs each layer.

<img src="screenshots/33-docker-build-start.jpg" alt="Built the image; Docker pulls the base image and runs each layer." width="850">

**Step 34.** The build finished and the image was named `hello-world`.

<img src="screenshots/34-docker-build-complete.jpg" alt="The build finished and the image was named hello-world." width="850">

**Step 35.** Confirmed the local image (205 MB).

<img src="screenshots/35-docker-images.jpg" alt="Confirmed the local image (205 MB)." width="850">

</details>

<details>
<summary><b>Stage 6: Authenticate and push to ECR</b> (steps 36–46)</summary>

**Step 36.** Returned to ECR in the console.

<img src="screenshots/36-reopen-ecr.jpg" alt="Returned to ECR in the console." width="850">

**Step 37.** Selected the repository and chose **View push commands**.

<img src="screenshots/37-view-push-commands.jpg" alt="Selected the repository and chose View push commands." width="850">

**Step 38.** Reviewed the login, build, tag and push commands.

<img src="screenshots/38-push-commands.jpg" alt="Reviewed the login, build, tag and push commands." width="850">

**Step 39.** Login failed: the root shell had no AWS credentials, because they were saved for `ec2-user` only.

<img src="screenshots/39-login-error-no-credentials.jpg" alt="Login failed: the root shell had no AWS credentials, because they were saved for ec2-user only." width="850">

**Step 40.** Fixed it by running `aws configure` in the root shell. Keys are hidden.

<img src="screenshots/40-aws-configure-root-shell.jpg" alt="Fixed it by running aws configure in the root shell. Keys are hidden." width="850">

**Step 41.** Docker login to ECR succeeded.

<img src="screenshots/41-ecr-login-succeeded.jpg" alt="Docker login to ECR succeeded." width="850">

**Step 42.** Rebuilt with the repository name; Docker reused cached layers.

<img src="screenshots/42-docker-build-repo-name.jpg" alt="Rebuilt with the repository name; Docker reused cached layers." width="850">

**Step 43.** The cached build finished in under a second.

<img src="screenshots/43-docker-build-cached.jpg" alt="The cached build finished in under a second." width="850">

**Step 44.** Tagged the image with the full ECR repository URI.

<img src="screenshots/44-docker-tag-image.jpg" alt="Tagged the image with the full ECR repository URI." width="850">

**Step 45.** Pushed all four layers; ECR returned the image digest.

<img src="screenshots/45-docker-push-complete.jpg" alt="Pushed all four layers; ECR returned the image digest." width="850">

**Step 46.** The `latest` image is in the private repository (90.16 MB compressed).

<img src="screenshots/46-image-in-ecr.jpg" alt="The latest image is in the private repository (90.16 MB compressed)." width="850">

</details>

<details>
<summary><b>Stage 7: Clean up</b> (steps 47–52)</summary>

**Step 47.** Selected the image for deletion.

<img src="screenshots/47-select-image-delete.jpg" alt="Selected the image for deletion." width="850">

**Step 48.** Confirmed the image deletion.

<img src="screenshots/48-confirm-image-delete.jpg" alt="Confirmed the image deletion." width="850">

**Step 49.** Selected the repository and chose **Delete**.

<img src="screenshots/49-select-repository-delete.jpg" alt="Selected the repository and chose Delete." width="850">

**Step 50.** Confirmed the repository deletion.

<img src="screenshots/50-confirm-repository-delete.jpg" alt="Confirmed the repository deletion." width="850">

**Step 51.** Opened the instance state menu to terminate the build server.

<img src="screenshots/51-terminate-instance-menu.jpg" alt="Opened the instance state menu to terminate the build server." width="850">

**Step 52.** Confirmed the instance termination.

<img src="screenshots/52-confirm-termination.jpg" alt="Confirmed the instance termination." width="850">

</details>

## Commands

Replace every value in `<ANGLE_BRACKETS>` with your own.

**Install and start Docker**

```bash
sudo yum update -y
sudo yum install docker -y
sudo systemctl start docker
sudo systemctl enable docker
docker --version
```

**Build, log in, tag and push**

```bash
export AWS_REGION=us-east-1
export ACCOUNT_ID=<ACCOUNT_ID>
export REPO=<REPOSITORY_NAME>
export REGISTRY=$ACCOUNT_ID.dkr.ecr.$AWS_REGION.amazonaws.com

sudo docker build -t hello-world .
sudo docker images

aws ecr get-login-password --region $AWS_REGION \
  | sudo docker login --username AWS --password-stdin $REGISTRY

sudo docker tag hello-world:latest $REGISTRY/$REPO:latest
sudo docker push $REGISTRY/$REPO:latest
```

## Security choices

| In this lab | Why it matters | Better choice |
|---|---|---|
| Root user access key | Full control of the account and cannot be limited | **Do not repeat this.** Attach an IAM role with ECR push permission to the EC2 instance, so no keys are stored |
| Private ECR repository | Only authorised users can pull | Good choice |
| AES-256 encryption at rest | Protects stored images | Use a KMS key if you need key control |
| Mutable tags | `latest` can be overwritten | Use immutable tags and version numbers |
| SSH open to `0.0.0.0/0` | Anyone can reach port 22 | Limit to your IP or use Session Manager |
| Base image `ubuntu:18.04` | Past standard support, so may lack security fixes | Move to a supported version and turn on image scanning |

## Cleanup

**Done in the lab**

1. Delete the image from ECR
2. Delete the ECR repository
3. Terminate the EC2 instance

**Also remove** (not shown in the screenshots)

- Delete the access key used in the lab and the downloaded key file
- Delete the `launch-wizard` security group if it is not used

## Key learnings

- ECR login uses a temporary token from the AWS CLI, valid for 12 hours, instead of a fixed Docker password.
- **Troubleshooting:** login failed with *Unable to locate credentials*. I had run `aws configure` as `ec2-user`, but was working as root. AWS CLI credentials belong to one Linux user. An IAM role avoids the problem completely.
- The image tag must contain the full registry address, or Docker does not know where to push.
- Docker reuses unchanged layers. The second build took 0.3 seconds instead of 21.3.

## Next steps

- Replace the access key with an EC2 IAM role
- Turn on scan on push and immutable tags
- Update the base image and use a smaller one
- Add a lifecycle policy to remove old images
- Run this image on ECS Fargate (see the Fargate lab)
- Automate build and push with GitHub Actions and OIDC

---
[Back to all labs](../README.md)
