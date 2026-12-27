# Serverless API as Code with AWS SAM

> A Python API defined in one template, tested locally and deployed with a few commands.

*Guided hands-on lab built for learning. It is not client work or a production system.*

## Architecture

```mermaid
flowchart LR
    subgraph Local["Local machine"]
        T["template.yaml<br/>app.py"] --> B["sam build"]
        B --> LT["Local test<br/>SAM + Docker"]
        B --> PK["sam package"]
    end
    subgraph AWS["AWS Cloud - us-east-1"]
        S3["S3<br/>managed bucket"] --> CF["CloudFormation<br/>stack"]
        CF -->|"Creates"| APIGW["API Gateway<br/>GET /hello"]
        CF -->|"Creates"| L["Lambda<br/>Python 3.12"]
        APIGW -->|"Invoke"| L
    end
    PK -->|"Upload code"| S3
    PK -->|"sam deploy"| CF
    U["Browser"] -->|"HTTPS"| APIGW
```

## Final result

The same function worked locally at `http://127.0.0.1:3000/hello` and on AWS. The live endpoint returned `{"message": "hello world"}`.

<img src="screenshots/81-prod-browser-response.jpg" alt="The live Prod endpoint returned {'message': 'hello world'}." width="850">

## Objective

Create a serverless Python API with the AWS Serverless Application Model (SAM), test it on a local machine, and deploy it to AWS using infrastructure as code.

## Example use case

*Illustrative scenario, not a real client or project.*

A developer builds small APIs by clicking through the AWS console. Each one takes time, and copies for testing and production end up different. With SAM, the function, API and permissions are described in one template, so the same app can be tested locally and deployed the same way every time.

## AWS services used

| Service | What it does here |
|---|---|
| AWS SAM | Template and CLI to build, test and deploy |
| AWS CloudFormation | Creates and deletes all resources as one stack |
| AWS Lambda | Runs the Python function |
| Amazon API Gateway | Public `GET /hello` endpoint |
| Amazon S3 | Stores the packaged code |
| AWS IAM | Deployment user and Lambda execution role |

## Prerequisites

- An AWS account and an identity allowed to deploy the stack
- AWS CLI and AWS SAM CLI
- Python 3.12, matching the Lambda runtime
- Docker Desktop, for local testing

## Step-by-step guide

94 screenshots in 12 stages. Select a stage to open it. Dark boxes hide account details and resource names.

<details>
<summary><b>Stage 1: Install the AWS SAM CLI</b> (steps 1–8)</summary>

**Step 1.** Opened the AWS guide and downloaded the Windows installer.

<img src="screenshots/01-sam-install-docs.jpg" alt="Opened the AWS guide and downloaded the Windows installer." width="850">

**Step 2.** Started the SAM CLI setup wizard.

<img src="screenshots/02-sam-installer-welcome.jpg" alt="Started the SAM CLI setup wizard." width="850">

**Step 3.** Accepted the licence.

<img src="screenshots/03-sam-installer-license.jpg" alt="Accepted the licence." width="850">

**Step 4.** Kept the default install location.

<img src="screenshots/04-sam-installer-location.jpg" alt="Kept the default install location." width="850">

**Step 5.** Started the installation.

<img src="screenshots/05-sam-installer-ready.jpg" alt="Started the installation." width="850">

**Step 6.** The SAM CLI was installed.

<img src="screenshots/06-sam-installer-complete.jpg" alt="The SAM CLI was installed." width="850">

**Step 7.** Opened a new Command Prompt so the updated PATH is loaded.

<img src="screenshots/07-open-command-prompt.jpg" alt="Opened a new Command Prompt so the updated PATH is loaded." width="850">

**Step 8.** Checked the CLI from the terminal. The correct flag is `sam --version`.

<img src="screenshots/08-sam-version-check.jpg" alt="Checked the CLI from the terminal. The correct flag is sam --version." width="850">

</details>

<details>
<summary><b>Stage 2: Create the project with sam init</b> (steps 9–16)</summary>

**Step 9.** The help output confirms that SAM works; ran `sam init`.

<img src="screenshots/09-sam-init.jpg" alt="The help output confirms that SAM works; ran sam init." width="850">

**Step 10.** Chose **AWS Quick Start Templates**.

<img src="screenshots/10-template-source.jpg" alt="Chose AWS Quick Start Templates." width="850">

**Step 11.** Chose the **Hello World Example** template.

<img src="screenshots/11-hello-world-template.jpg" alt="Chose the Hello World Example template." width="850">

**Step 12.** Declined the default runtime to choose one manually.

<img src="screenshots/12-runtime-list.jpg" alt="Declined the default runtime to choose one manually." width="850">

**Step 13.** Selected Python 3.12.

<img src="screenshots/13-runtime-python312.jpg" alt="Selected Python 3.12." width="850">

**Step 14.** Chose Zip packaging and declined X-Ray, Application Insights and JSON logging.

<img src="screenshots/14-package-type-options.jpg" alt="Chose Zip packaging and declined X-Ray, Application Insights and JSON logging." width="850">

**Step 15.** Kept the default project name, `sam-app`.

<img src="screenshots/15-project-name.jpg" alt="Kept the default project name, sam-app." width="850">

**Step 16.** SAM generated the project.

<img src="screenshots/16-project-generated.jpg" alt="SAM generated the project." width="850">

</details>

<details>
<summary><b>Stage 3: Review the generated code</b> (steps 17–22)</summary>

**Step 17.** Located the `sam-app` folder.

<img src="screenshots/17-find-project-folder.jpg" alt="Located the sam-app folder." width="850">

**Step 18.** Reviewed the project files, including `template.yaml`.

<img src="screenshots/18-project-files.jpg" alt="Reviewed the project files, including template.yaml." width="850">

**Step 19.** `template.yaml` defines the Lambda function and a `GET /hello` API event.

<img src="screenshots/19-template-yaml.jpg" alt="template.yaml defines the Lambda function and a GET /hello API event." width="850">

**Step 20.** Opened the `hello_world` folder with the function code.

<img src="screenshots/20-hello-world-folder.jpg" alt="Opened the hello_world folder with the function code." width="850">

**Step 21.** `app.py` contains the Lambda handler.

<img src="screenshots/21-app-py.jpg" alt="app.py contains the Lambda handler." width="850">

**Step 22.** Moved into the project folder.

<img src="screenshots/22-cd-sam-app.jpg" alt="Moved into the project folder." width="850">

</details>

<details>
<summary><b>Stage 4: Install Python and build</b> (steps 23–27)</summary>

**Step 23.** Downloaded Python 3.12.2 to match the Lambda runtime.

<img src="screenshots/23-python-download.jpg" alt="Downloaded Python 3.12.2 to match the Lambda runtime." width="850">

**Step 24.** Installed Python and added it to PATH.

<img src="screenshots/24-python-installer.jpg" alt="Installed Python and added it to PATH." width="850">

**Step 25.** Installation in progress.

<img src="screenshots/25-python-install-progress.jpg" alt="Installation in progress." width="850">

**Step 26.** Python was installed.

<img src="screenshots/26-python-install-complete.jpg" alt="Python was installed." width="850">

**Step 27.** Ran `sam build`; the build succeeded.

<img src="screenshots/27-sam-build-succeeded.jpg" alt="Ran sam build; the build succeeded." width="850">

</details>

<details>
<summary><b>Stage 5: Install Docker for local testing</b> (steps 28–34)</summary>

**Step 28.** Downloaded Docker Desktop, which SAM uses to emulate Lambda.

<img src="screenshots/28-docker-download.jpg" alt="Downloaded Docker Desktop, which SAM uses to emulate Lambda." width="850">

**Step 29.** Docker Desktop installation in progress.

<img src="screenshots/29-docker-unpacking.jpg" alt="Docker Desktop installation in progress." width="850">

**Step 30.** Docker was installed; restarted Windows.

<img src="screenshots/30-docker-install-succeeded.jpg" alt="Docker was installed; restarted Windows." width="850">

**Step 31.** Accepted the Docker terms.

<img src="screenshots/31-docker-terms.jpg" alt="Accepted the Docker terms." width="850">

**Step 32.** Used the recommended settings.

<img src="screenshots/32-docker-finish-setup.jpg" alt="Used the recommended settings." width="850">

**Step 33.** Skipped sign-in, which is optional.

<img src="screenshots/33-docker-skip-sign-in.jpg" alt="Skipped sign-in, which is optional." width="850">

**Step 34.** The Docker engine is running.

<img src="screenshots/34-docker-running.jpg" alt="The Docker engine is running." width="850">

</details>

<details>
<summary><b>Stage 6: Test the function locally</b> (steps 35–40)</summary>

**Step 35.** Invoked the function locally with a sample event and got status 200.

<img src="screenshots/35-sam-local-invoke.jpg" alt="Invoked the function locally with a sample event and got status 200." width="850">

**Step 36.** Located the sample event file.

<img src="screenshots/36-events-folder.jpg" alt="Located the sample event file." width="850">

**Step 37.** Reviewed the sample API Gateway event.

<img src="screenshots/37-event-json.jpg" alt="Reviewed the sample API Gateway event." width="850">

**Step 38.** Started a local API at `http://127.0.0.1:3000/hello`.

<img src="screenshots/38-sam-local-start-api.jpg" alt="Started a local API at http://127.0.0.1:3000/hello." width="850">

**Step 39.** The local endpoint returned `{"message": "hello world"}`.

<img src="screenshots/39-local-browser-response.jpg" alt="The local endpoint returned {'message': 'hello world'}." width="850">

**Step 40.** Logs show the 200 response; stopped the local API.

<img src="screenshots/40-stop-local-api.jpg" alt="Logs show the 200 response; stopped the local API." width="850">

</details>

<details>
<summary><b>Stage 7: Create an IAM user and access key</b> (steps 41–52)</summary>

**Step 41.** Searched for IAM and opened it.

<img src="screenshots/41-search-iam.jpg" alt="Searched for IAM and opened it." width="850">

**Step 42.** Selected **Create user**.

<img src="screenshots/42-create-iam-user.jpg" alt="Selected Create user." width="850">

**Step 43.** Named the user `Admin` with console access.

<img src="screenshots/43-iam-user-details.jpg" alt="Named the user Admin with console access." width="850">

**Step 44.** Set a custom password (masked).

<img src="screenshots/44-iam-user-password.jpg" alt="Set a custom password (masked)." width="850">

**Step 45.** Attached `AdministratorAccess`. This is broader than needed; see Security choices.

<img src="screenshots/45-attach-administrator-policy.jpg" alt="Attached AdministratorAccess. This is broader than needed; see Security choices." width="850">

**Step 46.** Continued without a permissions boundary.

<img src="screenshots/46-permissions-next.jpg" alt="Continued without a permissions boundary." width="850">

**Step 47.** Reviewed the permissions and created the user.

<img src="screenshots/47-review-create-user.jpg" alt="Reviewed the permissions and created the user." width="850">

**Step 48.** The user was created. The account ID is hidden.

<img src="screenshots/48-user-created.jpg" alt="The user was created. The account ID is hidden." width="850">

**Step 49.** Opened the user's **Security credentials** tab.

<img src="screenshots/49-user-security-credentials.jpg" alt="Opened the user's Security credentials tab." width="850">

**Step 50.** Selected **Create access key**.

<img src="screenshots/50-create-access-key.jpg" alt="Selected Create access key." width="850">

**Step 51.** Selected the CLI use case and acknowledged the alternatives AWS recommends.

<img src="screenshots/51-access-key-use-case.jpg" alt="Selected the CLI use case and acknowledged the alternatives AWS recommends." width="850">

**Step 52.** The access key was created. Values are hidden.

<img src="screenshots/52-access-key-created.jpg" alt="The access key was created. Values are hidden." width="850">

</details>

<details>
<summary><b>Stage 8: Create an S3 bucket</b> (steps 53–56)</summary>

**Step 53.** Searched for S3 and opened it.

<img src="screenshots/53-search-s3.jpg" alt="Searched for S3 and opened it." width="850">

**Step 54.** Selected **Create bucket**.

<img src="screenshots/54-create-bucket.jpg" alt="Selected Create bucket." width="850">

**Step 55.** Entered a bucket name in `us-east-1`.

<img src="screenshots/55-bucket-name.jpg" alt="Entered a bucket name in us-east-1." width="850">

**Step 56.** Kept the default SSE-S3 encryption and created the bucket.

<img src="screenshots/56-bucket-encryption-create.jpg" alt="Kept the default SSE-S3 encryption and created the bucket." width="850">

</details>

<details>
<summary><b>Stage 9: Configure the CLI and package the app</b> (steps 57–64)</summary>

**Step 57.** Configured a named CLI profile. Keys are hidden.

<img src="screenshots/57-aws-configure-profile.jpg" alt="Configured a named CLI profile. Keys are hidden." width="850">

**Step 58.** Ran `sam package`; SAM starts creating its managed bucket.

<img src="screenshots/58-sam-package-start.jpg" alt="Ran sam package; SAM starts creating its managed bucket." width="850">

**Step 59.** SAM created a managed bucket, uploaded the code and wrote `packaged.yaml`.

<img src="screenshots/59-sam-package-complete.jpg" alt="SAM created a managed bucket, uploaded the code and wrote packaged.yaml." width="850">

**Step 60.** Confirmed `packaged.yaml` in the project folder.

<img src="screenshots/60-packaged-yaml-file.jpg" alt="Confirmed packaged.yaml in the project folder." width="850">

**Step 61.** Ran it again; SAM skipped the upload because the code had not changed.

<img src="screenshots/61-sam-package-rerun.jpg" alt="Ran it again; SAM skipped the upload because the code had not changed." width="850">

**Step 62.** Tried another bucket name. SAM still used its managed bucket, because `--resolve-s3` takes no value.

<img src="screenshots/62-sam-package-other-bucket.jpg" alt="Tried another bucket name. SAM still used its managed bucket, because --resolve-s3 takes no value." width="850">

**Step 63.** In `packaged.yaml`, `CodeUri` now points to S3.

<img src="screenshots/63-packaged-yaml-codeuri.jpg" alt="In packaged.yaml, CodeUri now points to S3." width="850">

**Step 64.** The SAM-managed bucket appears in S3.

<img src="screenshots/64-s3-buckets-list.jpg" alt="The SAM-managed bucket appears in S3." width="850">

</details>

<details>
<summary><b>Stage 10: Deploy with CloudFormation</b> (steps 65–68)</summary>

**Step 65.** Ran `sam deploy` with the packaged template and `CAPABILITY_IAM`.

<img src="screenshots/65-sam-deploy.jpg" alt="Ran sam deploy with the packaged template and CAPABILITY_IAM." width="850">

**Step 66.** Reviewed the changeset of six resources and approved it.

<img src="screenshots/66-changeset-review.jpg" alt="Reviewed the changeset of six resources and approved it." width="850">

**Step 67.** CloudFormation creates the role, function and API.

<img src="screenshots/67-stack-events.jpg" alt="CloudFormation creates the role, function and API." width="850">

**Step 68.** The stack was created; outputs include the API endpoint.

<img src="screenshots/68-stack-outputs.jpg" alt="The stack was created; outputs include the API endpoint." width="850">

</details>

<details>
<summary><b>Stage 11: Verify the deployed resources</b> (steps 69–82)</summary>

**Step 69.** Searched for CloudFormation and opened it.

<img src="screenshots/69-search-cloudformation.jpg" alt="Searched for CloudFormation and opened it." width="850">

**Step 70.** Both the app stack and the SAM-managed stack are `CREATE_COMPLETE`.

<img src="screenshots/70-stacks-create-complete.jpg" alt="Both the app stack and the SAM-managed stack are CREATE_COMPLETE." width="850">

**Step 71.** Reviewed the application stack.

<img src="screenshots/71-stack-details.jpg" alt="Reviewed the application stack." width="850">

**Step 72.** Searched for Lambda and opened it.

<img src="screenshots/72-search-lambda.jpg" alt="Searched for Lambda and opened it." width="850">

**Step 73.** The deployed function uses Python 3.12.

<img src="screenshots/73-lambda-function-list.jpg" alt="The deployed function uses Python 3.12." width="850">

**Step 74.** API Gateway is attached as the trigger.

<img src="screenshots/74-lambda-function-overview.jpg" alt="API Gateway is attached as the trigger." width="850">

**Step 75.** The deployed code matches `app.py`.

<img src="screenshots/75-lambda-code.jpg" alt="The deployed code matches app.py." width="850">

**Step 76.** The trigger shows the `GET /hello` endpoint.

<img src="screenshots/76-lambda-trigger.jpg" alt="The trigger shows the GET /hello endpoint." width="850">

**Step 77.** Searched for API Gateway and opened it.

<img src="screenshots/77-search-api-gateway.jpg" alt="Searched for API Gateway and opened it." width="850">

**Step 78.** SAM created the REST API (edge-optimized).

<img src="screenshots/78-rest-api-created.jpg" alt="SAM created the REST API (edge-optimized)." width="850">

**Step 79.** The `Prod` stage and its invoke URL.

<img src="screenshots/79-api-stage-prod.jpg" alt="The Prod stage and its invoke URL." width="850">

**Step 80.** SAM also created a stage named `Stage`, with its own invoke URL.

<img src="screenshots/80-api-stage-stage.jpg" alt="SAM also created a stage named Stage, with its own invoke URL." width="850">

**Step 81.** The live `Prod` endpoint returned `{"message": "hello world"}`.

<img src="screenshots/81-prod-browser-response.jpg" alt="The live Prod endpoint returned {'message': 'hello world'}." width="850">

**Step 82.** The `Stage` endpoint returned the same response.

<img src="screenshots/82-stage-browser-response.jpg" alt="The Stage endpoint returned the same response." width="850">

</details>

<details>
<summary><b>Stage 12: Clean up</b> (steps 83–94)</summary>

**Step 83.** Deleted the application stack from the CLI.

<img src="screenshots/83-delete-app-stack.jpg" alt="Deleted the application stack from the CLI." width="850">

**Step 84.** Requested deletion of the SAM-managed stack.

<img src="screenshots/84-delete-managed-stack.jpg" alt="Requested deletion of the SAM-managed stack." width="850">

**Step 85.** Deletion failed. The managed bucket still contained files and had to be emptied.

<img src="screenshots/85-managed-stack-delete-failed.jpg" alt="Deletion failed. The managed bucket still contained files and had to be emptied." width="850">

**Step 86.** Retried with **Force delete this entire stack**.

<img src="screenshots/86-force-delete-stack.jpg" alt="Retried with Force delete this entire stack." width="850">

**Step 87.** Confirmed that the Lambda function is gone.

<img src="screenshots/87-lambda-removed.jpg" alt="Confirmed that the Lambda function is gone." width="850">

**Step 88.** Confirmed that the API is gone.

<img src="screenshots/88-api-removed.jpg" alt="Confirmed that the API is gone." width="850">

**Step 89.** Selected the managed bucket and chose **Empty**.

<img src="screenshots/89-empty-managed-bucket.jpg" alt="Selected the managed bucket and chose Empty." width="850">

**Step 90.** Confirmed permanent deletion of the objects.

<img src="screenshots/90-confirm-empty-bucket.jpg" alt="Confirmed permanent deletion of the objects." width="850">

**Step 91.** Selected the empty bucket and chose **Delete**.

<img src="screenshots/91-delete-managed-bucket.jpg" alt="Selected the empty bucket and chose Delete." width="850">

**Step 92.** Confirmed the bucket deletion.

<img src="screenshots/92-confirm-delete-bucket.jpg" alt="Confirmed the bucket deletion." width="850">

**Step 93.** Selected the IAM user and chose **Delete**.

<img src="screenshots/93-select-iam-user-delete.jpg" alt="Selected the IAM user and chose Delete." width="850">

**Step 94.** Confirmed. This also deletes the user's access keys.

<img src="screenshots/94-confirm-delete-iam-user.jpg" alt="Confirmed. This also deletes the user's access keys." width="850">

</details>

## Commands

Replace every value in `<ANGLE_BRACKETS>` with your own.

**Create, build and test locally**

```bash
sam --version
sam init            # Quick Start > Hello World > python3.12 > Zip
cd sam-app
sam build
sam local invoke "HelloWorldFunction" -e events/event.json
sam local start-api   # then open http://127.0.0.1:3000/hello
```

**Package and deploy**

```bash
aws configure --profile <PROFILE>

# --resolve-s3 is a switch: SAM creates and uses its own bucket
sam package --resolve-s3 --output-template-file packaged.yaml --profile <PROFILE>

sam deploy --template-file packaged.yaml \
  --stack-name <STACK_NAME> \
  --capabilities CAPABILITY_IAM --profile <PROFILE>
```

**Delete everything**

```bash
aws cloudformation delete-stack --stack-name <STACK_NAME> --region us-east-1
# Empty the managed bucket before deleting this stack
aws cloudformation delete-stack --stack-name aws-sam-cli-managed-default --region us-east-1
```

## Security choices

| In this lab | Why it matters | Better choice |
|---|---|---|
| IAM user instead of root | Root is not used for deployment | Good; temporary credentials from IAM Identity Center are better |
| `AdministratorAccess` policy | Far more access than this app needs | Use a limited deployment role |
| Long-lived access key | Works until it is deleted | Use short-term credentials. The key was deleted with the user |
| `CAPABILITY_IAM` | You must approve that the stack creates IAM roles | Read the changeset before approving |
| Public API without authorization | Anyone can call it | Add an authorizer and throttling |

## Cleanup

**Done in the lab**

1. Delete the application stack, which removes Lambda, API Gateway and the role
2. Delete the SAM-managed stack
3. Empty and delete the SAM-managed S3 bucket
4. Delete the IAM user and its access key

**Also remove** (not shown in the screenshots)

- Delete the S3 bucket you created yourself; it is not part of either stack
- Remove the profile from `~/.aws/credentials`
- Delete the Lambda log group in CloudWatch, if one was created

## Key learnings

- One short template created six AWS resources, with permissions included.
- Local testing with Docker finds mistakes before anything is deployed.
- `--resolve-s3` takes no bucket name. SAM ignored the names I typed and used its own managed bucket. To choose a bucket, use `--s3-bucket <name>`.
- **Troubleshooting:** the managed stack ended in `DELETE_FAILED`, because CloudFormation cannot delete a bucket that still contains files. I emptied it first.
- Deleting one stack removes the whole application, which is much safer than deleting resources one by one.

## Next steps

- Add a DynamoDB table and a second endpoint
- Write unit tests and run them before each deployment
- Deploy from GitHub Actions using OIDC, with no stored keys
- Turn on X-Ray tracing and JSON logs
- Create separate dev and prod stacks from the same template

---
[Back to all labs](../README.md)
