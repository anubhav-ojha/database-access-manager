# RDS User Guard – AWS Lambda

## Overview
This AWS Lambda function allows you to **enable** or **disable** users in an Amazon RDS MySQL database dynamically.  
It executes SQL statements (`ALTER USER ... ACCOUNT LOCK/UNLOCK`) to manage user access.

---

## Features
- Enable or disable MySQL user accounts on demand
- Trigger via API Gateway, EventBridge, or other AWS services
- Accepts input via:
  - Event payload
  - Environment variables

---

## Inputs
The function accepts two inputs:

1. **target_user** – MySQL username to be modified  
2. **action** – Either `enable` or `disable`

You can pass them either as:
- Environment variables (`TARGET_USER`, `ACTION`)  
- Event JSON payload:
  ```json
  {
    "target_user": "test_user",
    "action": "disable"
  }
