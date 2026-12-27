# EC2 CPU Monitoring with CloudWatch Alarms and SNS

> An EC2 instance that sends an email alert when its CPU usage reaches 80%.

*Guided hands-on lab built for learning. It is not client work or a production system.*

## Architecture

```mermaid
flowchart LR
    U["Engineer"] -->|"EC2 Instance Connect"| EC2
    subgraph AWS["AWS Cloud - us-east-1"]
        EC2["EC2 t2.micro<br/>stress --cpu 8"] -->|"CPUUtilization metric"| CW["CloudWatch alarm<br/>CPU >= 80%"]
        CW -->|"In alarm"| SNS["SNS topic"]
    end
    SNS -->|"Email"| M["Subscriber inbox"]
```

## Final result

CPU rose to **99.32%**, the alarm changed to *In alarm*, and SNS delivered the email. After the load stopped, the alarm returned to *OK*.

<img src="screenshots/38-alarm-email-received.jpg" alt="Received the ALARM email: CPU was 99.32%, above the 80% threshold." width="850">

<img src="screenshots/39-alarm-in-alarm-state.jpg" alt="CloudWatch shows the alarm In alarm with CPU above the threshold." width="850">

## Objective

Monitor the CPU usage of an EC2 instance, raise an alarm when it reaches 80%, and send an email notification automatically. The alarm is tested by putting real load on the server, not only by configuring it.

## Example use case

*Illustrative scenario, not a real client or project.*

A small team runs an internal web app on one EC2 instance. Users sometimes report that it is slow, and nobody notices until they complain. With this setup, the team gets an email within minutes of the CPU reaching 80%, so they can investigate before users are affected.

## AWS services used

| Service | What it does here |
|---|---|
| Amazon EC2 | Linux server being monitored |
| Amazon CloudWatch | Collects the CPU metric and evaluates the alarm |
| Amazon SNS | Sends the email notification |
| EC2 Instance Connect | Browser-based SSH access |
| Security groups | Control inbound traffic |

## Prerequisites

- An AWS account with permission to use EC2, CloudWatch and SNS
- An email address you can open to confirm the SNS subscription
- Basic Linux command-line knowledge

## Step-by-step guide

45 screenshots in 6 stages. Select a stage to open it. Dark boxes hide account details and resource names.

<details>
<summary><b>Stage 1: Launch the EC2 instance</b> (steps 1–14)</summary>

**Step 1.** Opened the AWS console and confirmed the Region is `us-east-1` (N. Virginia).

<img src="screenshots/01-console-home-region.jpg" alt="Opened the AWS console and confirmed the Region is us-east-1 (N. Virginia)." width="850">

**Step 2.** Searched for EC2 and opened the service.

<img src="screenshots/02-search-ec2.jpg" alt="Searched for EC2 and opened the service." width="850">

**Step 3.** Opened **Instances** and selected **Launch instances**.

<img src="screenshots/03-ec2-instances-launch.jpg" alt="Opened Instances and selected Launch instances." width="850">

**Step 4.** Gave the instance a Name tag so it is easy to find in metrics later.

<img src="screenshots/04-instance-name-tag.jpg" alt="Gave the instance a Name tag so it is easy to find in metrics later." width="850">

**Step 5.** Selected the Amazon Linux 2023 AMI (64-bit x86).

<img src="screenshots/05-select-amazon-linux-ami.jpg" alt="Selected the Amazon Linux 2023 AMI (64-bit x86)." width="850">

**Step 6.** Selected `t2.micro` (1 vCPU, 1 GiB), which is enough for a CPU test.

<img src="screenshots/06-select-t2-micro.jpg" alt="Selected t2.micro (1 vCPU, 1 GiB), which is enough for a CPU test." width="850">

**Step 7.** Opened the key pair section to create a new login key.

<img src="screenshots/07-key-pair-section.jpg" alt="Opened the key pair section to create a new login key." width="850">

**Step 8.** Created an RSA key pair in `.ppk` format for PuTTY.

<img src="screenshots/08-create-key-pair.jpg" alt="Created an RSA key pair in .ppk format for PuTTY." width="850">

**Step 9.** Created a security group allowing SSH and HTTP. SSH was open to `0.0.0.0/0`; see Security choices.

<img src="screenshots/09-security-group-rules.jpg" alt="Created a security group allowing SSH and HTTP. SSH was open to 0.0.0.0/0; see Security choices." width="850">

**Step 10.** Reviewed AMI, type, firewall and 8 GiB storage, then launched.

<img src="screenshots/10-launch-summary.jpg" alt="Reviewed AMI, type, firewall and 8 GiB storage, then launched." width="850">

**Step 11.** AWS confirmed that the launch was initiated.

<img src="screenshots/11-launch-success.jpg" alt="AWS confirmed that the launch was initiated." width="850">

**Step 12.** Instance is running while status checks initialise.

<img src="screenshots/12-status-initializing.jpg" alt="Instance is running while status checks initialise." width="850">

**Step 13.** Both status checks passed (2/2), so the instance is ready.

<img src="screenshots/13-status-checks-passed.jpg" alt="Both status checks passed (2/2), so the instance is ready." width="850">

**Step 14.** Reviewed the instance details tab.

<img src="screenshots/14-instance-details.jpg" alt="Reviewed the instance details tab." width="850">

</details>

<details>
<summary><b>Stage 2: Connect and generate CPU load</b> (steps 15–18)</summary>

**Step 15.** Selected the instance and chose **Connect**.

<img src="screenshots/15-select-connect.jpg" alt="Selected the instance and chose Connect." width="850">

**Step 16.** Used EC2 Instance Connect, a browser-based SSH session.

<img src="screenshots/16-ec2-instance-connect.jpg" alt="Used EC2 Instance Connect, a browser-based SSH session." width="850">

**Step 17.** Installed the `stress` load-testing package.

<img src="screenshots/17-install-stress-tool.jpg" alt="Installed the stress load-testing package." width="850">

**Step 18.** Started `stress` with 8 CPU workers to push CPU usage up.

<img src="screenshots/18-run-stress-cpu.jpg" alt="Started stress with 8 CPU workers to push CPU usage up." width="850">

</details>

<details>
<summary><b>Stage 3: Create the CloudWatch alarm</b> (steps 19–27)</summary>

**Step 19.** Searched for CloudWatch and opened it.

<img src="screenshots/19-search-cloudwatch.jpg" alt="Searched for CloudWatch and opened it." width="850">

**Step 20.** Opened the alarms area from the CloudWatch menu.

<img src="screenshots/20-cloudwatch-overview.jpg" alt="Opened the alarms area from the CloudWatch menu." width="850">

**Step 21.** Selected **Create alarm**.

<img src="screenshots/21-create-alarm.jpg" alt="Selected Create alarm." width="850">

**Step 22.** Started the wizard with **Select metric**.

<img src="screenshots/22-select-metric-start.jpg" alt="Started the wizard with Select metric." width="850">

**Step 23.** Chose the EC2 metric namespace.

<img src="screenshots/23-metric-namespace-ec2.jpg" alt="Chose the EC2 metric namespace." width="850">

**Step 24.** Chose **Per-Instance Metrics**.

<img src="screenshots/24-per-instance-metrics.jpg" alt="Chose Per-Instance Metrics." width="850">

**Step 25.** Selected `CPUUtilization` for this instance.

<img src="screenshots/25-select-cpuutilization.jpg" alt="Selected CPUUtilization for this instance." width="850">

**Step 26.** Set the statistic to Average and the period to 1 minute. The graph already shows the spike.

<img src="screenshots/26-metric-statistic-period.jpg" alt="Set the statistic to Average and the period to 1 minute. The graph already shows the spike." width="850">

**Step 27.** Set a static threshold: CPU greater than or equal to 80.

<img src="screenshots/27-threshold-80-percent.jpg" alt="Set a static threshold: CPU greater than or equal to 80." width="850">

</details>

<details>
<summary><b>Stage 4: Configure SNS email notification</b> (steps 28–35)</summary>

**Step 28.** Set the *In alarm* state to notify a new SNS topic with an email subscriber.

<img src="screenshots/28-create-sns-topic.jpg" alt="Set the In alarm state to notify a new SNS topic with an email subscriber." width="850">

**Step 29.** Reviewed the optional Lambda, Auto Scaling, EC2 and Systems Manager actions; none were added.

<img src="screenshots/29-other-alarm-actions.jpg" alt="Reviewed the optional Lambda, Auto Scaling, EC2 and Systems Manager actions; none were added." width="850">

**Step 30.** Reached the alarm name step (first draft of the name).

<img src="screenshots/30-alarm-name-draft.jpg" alt="Reached the alarm name step (first draft of the name)." width="850">

**Step 31.** Received the SNS subscription email and selected **Confirm subscription**.

<img src="screenshots/31-sns-confirmation-email.jpg" alt="Received the SNS subscription email and selected Confirm subscription." width="850">

**Step 32.** SNS confirmed the subscription. No alerts are delivered before this step.

<img src="screenshots/32-sns-subscription-confirmed.jpg" alt="SNS confirmed the subscription. No alerts are delivered before this step." width="850">

**Step 33.** Set the final alarm name: `CPU Utilization 80%`.

<img src="screenshots/33-alarm-name-final.jpg" alt="Set the final alarm name: CPU Utilization 80%." width="850">

**Step 34.** Reviewed the metric and condition; the load is already above the red threshold line.

<img src="screenshots/34-review-metric-condition.jpg" alt="Reviewed the metric and condition; the load is already above the red threshold line." width="850">

**Step 35.** Reviewed the notification action and created the alarm.

<img src="screenshots/35-review-actions-create.jpg" alt="Reviewed the notification action and created the alarm." width="850">

</details>

<details>
<summary><b>Stage 5: Test the alarm</b> (steps 36–39)</summary>

**Step 36.** The new alarm first shows *Insufficient data* while it waits for data points.

<img src="screenshots/36-alarm-insufficient-data.jpg" alt="The new alarm first shows Insufficient data while it waits for data points." width="850">

**Step 37.** Confirmed that `stress` was still running on the instance.

<img src="screenshots/37-stress-still-running.jpg" alt="Confirmed that stress was still running on the instance." width="850">

**Step 38.** Received the ALARM email: CPU was 99.32%, above the 80% threshold.

<img src="screenshots/38-alarm-email-received.jpg" alt="Received the ALARM email: CPU was 99.32%, above the 80% threshold." width="850">

**Step 39.** CloudWatch shows the alarm *In alarm* with CPU above the threshold.

<img src="screenshots/39-alarm-in-alarm-state.jpg" alt="CloudWatch shows the alarm In alarm with CPU above the threshold." width="850">

</details>

<details>
<summary><b>Stage 6: Stop the load and clean up</b> (steps 40–45)</summary>

**Step 40.** Closed the Instance Connect tab running the load test.

<img src="screenshots/40-stop-stress-session.jpg" alt="Closed the Instance Connect tab running the load test." width="850">

**Step 41.** Selected **Terminate (delete) instance**.

<img src="screenshots/41-terminate-instance-menu.jpg" alt="Selected Terminate (delete) instance." width="850">

**Step 42.** Confirmed termination; the root EBS volume is deleted with it by default.

<img src="screenshots/42-confirm-termination.jpg" alt="Confirmed termination; the root EBS volume is deleted with it by default." width="850">

**Step 43.** The alarm returned to *OK* once the load stopped.

<img src="screenshots/43-alarm-back-to-ok.jpg" alt="The alarm returned to OK once the load stopped." width="850">

**Step 44.** Selected the alarm and chose **Delete**.

<img src="screenshots/44-delete-alarm-menu.jpg" alt="Selected the alarm and chose Delete." width="850">

**Step 45.** Confirmed the alarm deletion.

<img src="screenshots/45-confirm-alarm-deletion.jpg" alt="Confirmed the alarm deletion." width="850">

</details>

## Commands

Replace every value in `<ANGLE_BRACKETS>` with your own.

**Run on the EC2 instance**

```bash
# Install the load-testing tool
sudo yum install stress -y

# Start 8 CPU workers (runs until stopped with Ctrl+C)
sudo stress --cpu 8

# Safer option: stop automatically after 10 minutes
sudo stress --cpu 8 --timeout 600
```

**CLI version of the alarm (the lab used the console)**

```bash
aws cloudwatch put-metric-alarm \
  --alarm-name "CPU Utilization 80%" \
  --namespace AWS/EC2 --metric-name CPUUtilization \
  --dimensions Name=InstanceId,Value=<INSTANCE_ID> \
  --statistic Average --period 300 --evaluation-periods 1 \
  --threshold 80 --comparison-operator GreaterThanOrEqualToThreshold \
  --alarm-actions arn:aws:sns:us-east-1:<ACCOUNT_ID>:<TOPIC_NAME>
```

## Security choices

| In this lab | Why it matters | Better choice |
|---|---|---|
| SSH open to `0.0.0.0/0` | Anyone can reach port 22 | Limit SSH to your own IP, or use Session Manager with no inbound port |
| HTTP open, but no web server used | Unneeded access | Remove the rule |
| SNS email subscription | Requires confirmation, so nobody is subscribed without agreeing | Keep as is |
| Private key file | Gives access to the server | Keep it out of Git with `.gitignore` |

## Cleanup

**Done in the lab**

1. Stop the `stress` process
2. Terminate the EC2 instance
3. Delete the CloudWatch alarm

**Also remove** (not shown in the screenshots)

- Delete the SNS topic and its email subscription
- Delete the key pair and the `launch-wizard` security group

## Key learnings

- An alarm is only proven once it has been triggered. Load testing confirmed the whole path from metric to email.
- EC2 basic monitoring sends data every **5 minutes**. This alarm used a 1-minute period, which explains why it can show *Insufficient data*. Use a 5-minute period, or turn on detailed monitoring.
- SNS email does not work until the recipient confirms the subscription.
- One data point is enough to trigger this alarm. Requiring several, such as 3 out of 3, reduces false alerts from short spikes.

## Next steps

- Create the same setup with Terraform or CloudFormation
- Turn on detailed monitoring and require 3 data points
- Install the CloudWatch agent to add memory and disk metrics
- Add an Auto Scaling group that adds instances when CPU stays high

---
[Back to all labs](../README.md)
