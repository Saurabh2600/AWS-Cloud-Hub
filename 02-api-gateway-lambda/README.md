# Serverless REST API with API Gateway and Lambda

> A public REST endpoint that runs a Node.js function, with no servers to manage.

*Guided hands-on lab built for learning. It is not client work or a production system.*

## Architecture

```mermaid
flowchart LR
    C["Browser"] -->|"GET /DEV"| APIGW
    subgraph AWS["AWS Cloud - us-east-1"]
        APIGW["API Gateway<br/>REST API, DEV stage"] -->|"Invoke"| L["Lambda<br/>Node.js"]
        L -->|"Response"| APIGW
        L -->|"Logs"| CW["CloudWatch Logs"]
        R["IAM execution role"] -.->|"Permissions"| L
    end
    APIGW -->|"JSON response"| C
```

## Final result

The deployed `DEV` URL returned the Lambda response in the browser. In the console tests, the first call took 292 ms and the second took 45 ms.

<img src="screenshots/25-browser-response.jpg" alt="Opened the invoke URL in a browser and received the Lambda response." width="850">

## Objective

Build a REST API with Amazon API Gateway that calls an AWS Lambda function, test it in the console, deploy it to a `DEV` stage and call it from a browser.

## Example use case

*Illustrative scenario, not a real client or project.*

A small business wants its website to call a simple backend, for example to check whether a service is available. Traffic is low and unpredictable, so paying for a server that runs all day makes little sense. With API Gateway and Lambda, there is no server to maintain and cost follows the number of requests.

## AWS services used

| Service | What it does here |
|---|---|
| AWS Lambda | Runs the function code |
| Amazon API Gateway | Provides the public REST endpoint, methods and stages |
| AWS IAM | Execution role for Lambda |
| Amazon CloudWatch Logs | Stores the function logs |

## Prerequisites

- An AWS account with permission to use Lambda, API Gateway and IAM
- A web browser, or `curl`, to call the API
- Basic JavaScript knowledge

## Step-by-step guide

33 screenshots in 6 stages. Select a stage to open it. Dark boxes hide account details and resource names.

<details>
<summary><b>Stage 1: Create the Lambda function</b> (steps 1–8)</summary>

**Step 1.** Opened the AWS console in `us-east-1`.

<img src="screenshots/01-console-home.jpg" alt="Opened the AWS console in us-east-1." width="850">

**Step 2.** Searched for Lambda and opened the service.

<img src="screenshots/02-search-lambda.jpg" alt="Searched for Lambda and opened the service." width="850">

**Step 3.** Opened **Functions** from the Lambda landing page.

<img src="screenshots/03-lambda-landing-page.jpg" alt="Opened Functions from the Lambda landing page." width="850">

**Step 4.** Started from an empty function list and chose **Create function**.

<img src="screenshots/04-functions-list-empty.jpg" alt="Started from an empty function list and chose Create function." width="850">

**Step 5.** Authored from scratch: name `lambda-api-gateway`, runtime Node.js 20.x.

<img src="screenshots/05-function-name-runtime.jpg" alt="Authored from scratch: name lambda-api-gateway, runtime Node.js 20.x." width="850">

**Step 6.** Kept the default execution role (CloudWatch Logs only) and created the function.

<img src="screenshots/06-create-function.jpg" alt="Kept the default execution role (CloudWatch Logs only) and created the function." width="850">

**Step 7.** The function was created successfully.

<img src="screenshots/07-function-created.jpg" alt="The function was created successfully." width="850">

**Step 8.** Reviewed the handler, which returns status 200 and "Hello from Lambda!".

<img src="screenshots/08-function-code.jpg" alt="Reviewed the handler, which returns status 200 and 'Hello from Lambda!'." width="850">

</details>

<details>
<summary><b>Stage 2: Create the REST API</b> (steps 9–12)</summary>

**Step 9.** Searched for API Gateway and opened it.

<img src="screenshots/09-search-api-gateway.jpg" alt="Searched for API Gateway and opened it." width="850">

**Step 10.** Chose **REST API** and selected **Build**.

<img src="screenshots/10-choose-rest-api.jpg" alt="Chose REST API and selected Build." width="850">

**Step 11.** Created a new API named `demo-Api` with a Regional endpoint.

<img src="screenshots/11-create-rest-api.jpg" alt="Created a new API named demo-Api with a Regional endpoint." width="850">

**Step 12.** The API was created; selected **Create method** on the root resource.

<img src="screenshots/12-api-created-add-method.jpg" alt="The API was created; selected Create method on the root resource." width="850">

</details>

<details>
<summary><b>Stage 3: Connect API Gateway to Lambda</b> (steps 13–15)</summary>

**Step 13.** Added a `GET` method with Lambda integration. Proxy integration was left off.

<img src="screenshots/13-get-method-lambda-integration.jpg" alt="Added a GET method with Lambda integration. Proxy integration was left off." width="850">

**Step 14.** Selected the Lambda function; API Gateway is granted permission to invoke it.

<img src="screenshots/14-select-lambda-function.jpg" alt="Selected the Lambda function; API Gateway is granted permission to invoke it." width="850">

**Step 15.** The method was created. The diagram shows the request and response path.

<img src="screenshots/15-method-execution-flow.jpg" alt="The method was created. The diagram shows the request and response path." width="850">

</details>

<details>
<summary><b>Stage 4: Test inside the console</b> (steps 16–19)</summary>

**Step 16.** Opened the **Test** tab for the method.

<img src="screenshots/16-open-test-tab.jpg" alt="Opened the Test tab for the method." width="850">

**Step 17.** Ran the test with no query strings or headers.

<img src="screenshots/17-run-method-test.jpg" alt="Ran the test with no query strings or headers." width="850">

**Step 18.** First test returned status 200 in 292 ms.

<img src="screenshots/18-test-result-first-run.jpg" alt="First test returned status 200 in 292 ms." width="850">

**Step 19.** Second test returned status 200 in 45 ms. The first call was slower, consistent with a cold start.

<img src="screenshots/19-test-result-second-run.jpg" alt="Second test returned status 200 in 45 ms. The first call was slower, consistent with a cold start." width="850">

</details>

<details>
<summary><b>Stage 5: Deploy to a stage and call it</b> (steps 20–25)</summary>

**Step 20.** Confirmed the API in the API list.

<img src="screenshots/20-api-list.jpg" alt="Confirmed the API in the API list." width="850">

**Step 21.** Selected **Deploy API** from the root resource.

<img src="screenshots/21-deploy-api.jpg" alt="Selected Deploy API from the root resource." width="850">

**Step 22.** Opened the deployment dialog.

<img src="screenshots/22-deploy-dialog.jpg" alt="Opened the deployment dialog." width="850">

**Step 23.** Created a new stage named `DEV` with a deployment description.

<img src="screenshots/23-new-stage-dev.jpg" alt="Created a new stage named DEV with a deployment description." width="850">

**Step 24.** The deployment is active and the stage has a public invoke URL.

<img src="screenshots/24-stage-invoke-url.jpg" alt="The deployment is active and the stage has a public invoke URL." width="850">

**Step 25.** Opened the invoke URL in a browser and received the Lambda response.

<img src="screenshots/25-browser-response.jpg" alt="Opened the invoke URL in a browser and received the Lambda response." width="850">

</details>

<details>
<summary><b>Stage 6: Clean up</b> (steps 26–33)</summary>

**Step 26.** Selected **Delete stage** for `DEV`.

<img src="screenshots/26-delete-stage-menu.jpg" alt="Selected Delete stage for DEV." width="850">

**Step 27.** Confirmed the stage deletion.

<img src="screenshots/27-confirm-delete-stage.jpg" alt="Confirmed the stage deletion." width="850">

**Step 28.** Selected the `GET` method and chose **Delete**.

<img src="screenshots/28-delete-method.jpg" alt="Selected the GET method and chose Delete." width="850">

**Step 29.** Confirmed the method deletion.

<img src="screenshots/29-confirm-delete-method.jpg" alt="Confirmed the method deletion." width="850">

**Step 30.** Selected **Delete API** from API actions.

<img src="screenshots/30-delete-api-menu.jpg" alt="Selected Delete API from API actions." width="850">

**Step 31.** Confirmed the API deletion.

<img src="screenshots/31-confirm-delete-api.jpg" alt="Confirmed the API deletion." width="850">

**Step 32.** Selected the Lambda function and chose **Delete**.

<img src="screenshots/32-delete-lambda-menu.jpg" alt="Selected the Lambda function and chose Delete." width="850">

**Step 33.** Confirmed. AWS notes that related logs and roles are kept, so they need separate cleanup.

<img src="screenshots/33-confirm-delete-lambda.jpg" alt="Confirmed. AWS notes that related logs and roles are kept, so they need separate cleanup." width="850">

</details>

## Commands

Replace every value in `<ANGLE_BRACKETS>` with your own.

**Function code (also in `src/index.mjs`)**

```javascript
export const handler = async (event) => {
  const response = {
    statusCode: 200,
    body: JSON.stringify('Hello from Lambda!'),
  };
  return response;
};
```

**Call the deployed API**

```bash
curl https://<API_ID>.execute-api.us-east-1.amazonaws.com/DEV
```

## Security choices

| In this lab | Why it matters | Better choice |
|---|---|---|
| Lambda execution role | Default role can only write logs | Good starting point; add only the permissions the code needs |
| API authorization set to `NONE` | Anyone with the URL can call it | Add IAM, Amazon Cognito or a Lambda authorizer |
| Stage throttling at the default (10,000 requests/s) | Too high for a small demo | Set a low limit to control cost and abuse |
| API ID in screenshots | Reveals the public endpoint | Hidden with a solid box |

## Cleanup

**Done in the lab**

1. Delete the `DEV` stage
2. Delete the `GET` method
3. Delete the REST API
4. Delete the Lambda function

**Also remove** (not shown in the screenshots)

- Delete the CloudWatch log group `/aws/lambda/lambda-api-gateway`
- Delete the execution role that Lambda created

## Key learnings

- Creating a method is not enough. The API must be **deployed to a stage** before anyone can call it.
- Proxy integration was off, so the browser shows the whole object, including `statusCode` and `body`. With **Lambda proxy integration**, API Gateway turns these into a real HTTP status and body.
- The first call was slower (292 ms compared with 45 ms), which is consistent with a Lambda cold start.
- Deleting a function does not delete its logs or IAM role.
- Runtimes expire. This lab used Node.js 20, which AWS deprecated on 30 April 2026. Use Node.js 22 or 24 when repeating it.

## Next steps

- Turn on proxy integration and return a clean JSON body
- Move the function to Node.js 24
- Add `POST` and `GET /items` methods backed by DynamoDB
- Protect the API with Amazon Cognito and set a throttling limit
- Deploy the same API as code (see the AWS SAM lab)

---
[Back to all labs](../README.md)
