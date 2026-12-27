# Run a Container on Amazon ECS with AWS Fargate

> An Apache web server running in a container, with no EC2 instances to manage.

*Guided hands-on lab built for learning. It is not client work or a production system.*

## Architecture

```mermaid
flowchart LR
    B["Browser"] -->|"HTTP port 80"| SG
    subgraph AWS["AWS Cloud - us-east-1"]
        subgraph VPC["Default VPC, public subnet"]
            SG["Security group<br/>allow port 80"] --> T["Fargate task<br/>httpd:2.4<br/>1 vCPU, 3 GB"]
        end
        CL["ECS cluster<br/>demo-cluster"] -->|"Uses"| TD["Task definition<br/>my-httpd:1"]
        TD -->|"Starts"| T
    end
    DH["Docker Hub"] -->|"httpd:2.4 image"| TD
```

## Final result

The Fargate task reached *Running*, and its public IP showed Apache's **"It works!"** page.

<img src="screenshots/33-it-works-page.jpg" alt="Opened the public IP and got Apache's 'It works!' page." width="850">

## Objective

Run a public Apache (`httpd`) container on Amazon ECS using AWS Fargate, allow web traffic with a security group, and open the page from a browser.

## Example use case

*Illustrative scenario, not a real client or project.*

A small team has a containerised web page to demonstrate to colleagues for a few hours. They do not want to create, patch or pay for a full server. With Fargate, they run one container, share the address and stop it when the demo is over.

## AWS services used

| Service | What it does here |
|---|---|
| Amazon ECS | Manages the cluster, task definition and task |
| AWS Fargate | Runs the container without servers |
| Amazon VPC and security groups | Network and firewall for the task |
| AWS IAM | Task execution role |
| AWS CloudFormation | Used by the console to create the cluster |

## Prerequisites

- An AWS account with permission to use ECS, EC2 networking and IAM
- A default VPC with public subnets
- Basic understanding of containers and ports

## Step-by-step guide

42 screenshots in 6 stages. Select a stage to open it. Dark boxes hide account details and resource names.

<details>
<summary><b>Stage 1: Create the security group</b> (steps 1–7)</summary>

**Step 1.** Opened the AWS console in `us-east-1`.

<img src="screenshots/01-console-home.jpg" alt="Opened the AWS console in us-east-1." width="850">

**Step 2.** Searched for EC2, where security groups are managed.

<img src="screenshots/02-search-ec2.jpg" alt="Searched for EC2, where security groups are managed." width="850">

**Step 3.** Opened **Security groups** from the EC2 dashboard.

<img src="screenshots/03-ec2-dashboard-security-groups.jpg" alt="Opened Security groups from the EC2 dashboard." width="850">

**Step 4.** Selected **Create security group**.

<img src="screenshots/04-create-security-group.jpg" alt="Selected Create security group." width="850">

**Step 5.** Added one inbound rule: HTTP on port 80 from anywhere. No SSH is needed with Fargate.

<img src="screenshots/05-inbound-http-rule.jpg" alt="Added one inbound rule: HTTP on port 80 from anywhere. No SSH is needed with Fargate." width="850">

**Step 6.** Kept the default outbound rule, which the task needs to pull its image, and created the group.

<img src="screenshots/06-outbound-rules-create.jpg" alt="Kept the default outbound rule, which the task needs to pull its image, and created the group." width="850">

**Step 7.** The security group was created with one inbound rule.

<img src="screenshots/07-security-group-created.jpg" alt="The security group was created with one inbound rule." width="850">

</details>

<details>
<summary><b>Stage 2: Create the ECS cluster</b> (steps 8–14)</summary>

**Step 8.** Searched for Elastic Container Service and opened it.

<img src="screenshots/08-search-ecs.jpg" alt="Searched for Elastic Container Service and opened it." width="850">

**Step 9.** Opened **Clusters** from the ECS landing page.

<img src="screenshots/09-ecs-landing-page.jpg" alt="Opened Clusters from the ECS landing page." width="850">

**Step 10.** Selected **Create cluster**.

<img src="screenshots/10-clusters-list-empty.jpg" alt="Selected Create cluster." width="850">

**Step 11.** Named the cluster `demo-cluster`.

<img src="screenshots/11-cluster-name.jpg" alt="Named the cluster demo-cluster." width="850">

**Step 12.** Selected AWS Fargate (serverless), so there are no EC2 hosts to manage.

<img src="screenshots/12-fargate-infrastructure.jpg" alt="Selected AWS Fargate (serverless), so there are no EC2 hosts to manage." width="850">

**Step 13.** Kept the optional settings at their defaults and created the cluster.

<img src="screenshots/13-create-cluster.jpg" alt="Kept the optional settings at their defaults and created the cluster." width="850">

**Step 14.** The cluster was created with no tasks running.

<img src="screenshots/14-cluster-created.jpg" alt="The cluster was created with no tasks running." width="850">

</details>

<details>
<summary><b>Stage 3: Create the task definition</b> (steps 15–23)</summary>

**Step 15.** Selected **Create new task definition**.

<img src="screenshots/15-new-task-definition.jpg" alt="Selected Create new task definition." width="850">

**Step 16.** Named the task definition family `my-httpd`.

<img src="screenshots/16-task-definition-family.jpg" alt="Named the task definition family my-httpd." width="850">

**Step 17.** Chose Fargate, Linux/X86_64, 1 vCPU and 3 GB memory.

<img src="screenshots/17-task-size-launch-type.jpg" alt="Chose Fargate, Linux/X86_64, 1 vCPU and 3 GB memory." width="850">

**Step 18.** Added a container using the public `httpd:2.4` image on port 80.

<img src="screenshots/18-container-image-port.jpg" alt="Added a container using the public httpd:2.4 image on port 80." width="850">

**Step 19.** Turned log collection off to keep the lab small. I would keep it on in real use.

<img src="screenshots/19-log-collection-off.jpg" alt="Turned log collection off to keep the lab small. I would keep it on in real use." width="850">

**Step 20.** Created the task definition.

<img src="screenshots/20-create-task-definition.jpg" alt="Created the task definition." width="850">

**Step 21.** Revision `my-httpd:1` is active and uses the `awsvpc` network mode.

<img src="screenshots/21-task-definition-created.jpg" alt="Revision my-httpd:1 is active and uses the awsvpc network mode." width="850">

**Step 22.** Reviewed the generated JSON.

<img src="screenshots/22-task-definition-json.jpg" alt="Reviewed the generated JSON." width="850">

**Step 23.** The task definition appears in the list as active.

<img src="screenshots/23-task-definition-list.jpg" alt="The task definition appears in the list as active." width="850">

</details>

<details>
<summary><b>Stage 4: Run the container</b> (steps 24–31)</summary>

**Step 24.** Opened `demo-cluster`.

<img src="screenshots/24-open-cluster.jpg" alt="Opened demo-cluster." width="850">

**Step 25.** Selected **Create** on the Services tab.

<img src="screenshots/25-create-from-cluster.jpg" alt="Selected Create on the Services tab." width="850">

**Step 26.** Selected launch type `FARGATE` with the latest platform version.

<img src="screenshots/26-launch-type-fargate.jpg" alt="Selected launch type FARGATE with the latest platform version." width="850">

**Step 27.** Chose a standalone **Task**, the `my-httpd` family and one desired task.

<img src="screenshots/27-standalone-task.jpg" alt="Chose a standalone Task, the my-httpd family and one desired task." width="850">

**Step 28.** Used the default VPC, the new security group and a public IP.

<img src="screenshots/28-networking-public-ip.jpg" alt="Used the default VPC, the new security group and a public IP." width="850">

**Step 29.** Created the task.

<img src="screenshots/29-create-task.jpg" alt="Created the task." width="850">

**Step 30.** The task was launched and is pending.

<img src="screenshots/30-task-launched-pending.jpg" alt="The task was launched and is pending." width="850">

**Step 31.** The task status changed to *Running*.

<img src="screenshots/31-task-running.jpg" alt="The task status changed to Running." width="850">

</details>

<details>
<summary><b>Stage 5: Verify in the browser</b> (steps 32–33)</summary>

**Step 32.** Opened the task details to find its public IP.

<img src="screenshots/32-task-public-ip.jpg" alt="Opened the task details to find its public IP." width="850">

**Step 33.** Opened the public IP and got Apache's "It works!" page.

<img src="screenshots/33-it-works-page.jpg" alt="Opened the public IP and got Apache's 'It works!' page." width="850">

</details>

<details>
<summary><b>Stage 6: Clean up</b> (steps 34–42)</summary>

**Step 34.** Selected the task definition for cleanup.

<img src="screenshots/34-select-task-definition.jpg" alt="Selected the task definition for cleanup." width="850">

**Step 35.** Chose **Deregister** for revision 1.

<img src="screenshots/35-deregister-menu.jpg" alt="Chose Deregister for revision 1." width="850">

**Step 36.** Confirmed. Tasks that are already running are not affected.

<img src="screenshots/36-confirm-deregister.jpg" alt="Confirmed. Tasks that are already running are not affected." width="850">

**Step 37.** The task was still running, so it still had to be stopped.

<img src="screenshots/37-task-still-running.jpg" alt="The task was still running, so it still had to be stopped." width="850">

**Step 38.** Selected the task and chose **Stop selected**.

<img src="screenshots/38-stop-task-menu.jpg" alt="Selected the task and chose Stop selected." width="850">

**Step 39.** Confirmed the stop.

<img src="screenshots/39-confirm-stop-task.jpg" alt="Confirmed the stop." width="850">

**Step 40.** The task was stopped, which ends Fargate compute charges.

<img src="screenshots/40-task-stopped.jpg" alt="The task was stopped, which ends Fargate compute charges." width="850">

**Step 41.** Selected **Delete cluster**.

<img src="screenshots/41-delete-cluster.jpg" alt="Selected Delete cluster." width="850">

**Step 42.** Confirmed the deletion, which also removes the CloudFormation stack behind the cluster.

<img src="screenshots/42-confirm-delete-cluster.jpg" alt="Confirmed the deletion, which also removes the CloudFormation stack behind the cluster." width="850">

</details>

## Commands

Replace every value in `<ANGLE_BRACKETS>` with your own.

**CLI version of the console steps (not used in the lab)**

```bash
# Register the task definition from this repo
# (replace <ACCOUNT_ID> in the file first)
aws ecs register-task-definition \
  --cli-input-json file://src/task-definition.json

aws ecs create-cluster --cluster-name demo-cluster

aws ecs run-task \
  --cluster demo-cluster --launch-type FARGATE \
  --task-definition my-httpd:1 --count 1 \
  --network-configuration "awsvpcConfiguration={subnets=[<SUBNET_ID>],securityGroups=[<SG_ID>],assignPublicIp=ENABLED}"
```

**CLI cleanup**

```bash
aws ecs stop-task --cluster demo-cluster --task <TASK_ID>
aws ecs deregister-task-definition --task-definition my-httpd:1
aws ecs delete-cluster --cluster demo-cluster
aws ec2 delete-security-group --group-id <SG_ID>
```

## Security choices

| In this lab | Why it matters | Better choice |
|---|---|---|
| Only port 80 is open | No SSH and no server to log in to | Good choice; keep it minimal |
| HTTP without encryption | Traffic can be read in transit | Use a load balancer with HTTPS |
| Public IP on the task | Task is directly on the internet | Place tasks in private subnets behind a load balancer |
| No task role | The container has no AWS permissions | Good choice, because it needs none |
| Log collection turned off | No logs if something fails | Turn on CloudWatch Logs |

## Cleanup

**Done in the lab**

1. Deregister the task definition
2. Stop the running task
3. Delete the ECS cluster

**Also remove** (not shown in the screenshots)

- Delete the `ECS-SG` security group

## Key learnings

- A **task definition** is the blueprint, a **task** is a running copy, and a **service** keeps the chosen number of tasks running.
- I ran a standalone task. If it stops, nothing restarts it. A web app in real use should be an ECS **service**.
- Deregistering a task definition does **not** stop tasks already using it. The task kept running, and costing money, until I stopped it.
- With `awsvpc` networking, each task has its own network interface, so the security group applies directly to the task.
- 1 vCPU and 3 GB is generous for a static page. 0.25 vCPU and 0.5 GB would cost less.

## Next steps

- Run the task as an ECS service with two tasks
- Add an Application Load Balancer with HTTPS
- Turn on CloudWatch Logs and a health check
- Use your own image from ECR (see the ECR lab)
- Add service auto scaling and deploy with GitHub Actions

---
[Back to all labs](../README.md)
