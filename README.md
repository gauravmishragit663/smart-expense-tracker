# Smart Personal Expense Tracker (AWS)

A serverless project that helps you track expenses using AWS services:
- **S3** → stores uploaded CSV expense files
- **Lambda** → parses, categorizes, and processes transactions
- **DynamoDB** → stores structured transactions
- **S3 (processed)** → saves cleaned JSONL data for analytics

---

## 🚀 Workflow
1. Upload `expenses.csv` to the S3 bucket (under `uploads/`).
2. Lambda triggers, categorizes expenses, saves results to DynamoDB.
3. Processed JSONL is saved in `processed/` for analytics.

---

## 📂 Files
- `lambda/lambda_function.py` → Lambda function code
- `sample-data/expenses.csv` → Example input data
- `.gitignore` → Ignore unnecessary files
- `README.md` → Documentation

---

## 🛠 Setup
1. Create S3 bucket with `uploads/` and `processed/`.
2. Create DynamoDB table `Transactions` (PK: `transactionId`).
3. Deploy Lambda with the provided code.
4. Set environment variables:
   - `DDB_TABLE=Transactions`
   - `PROCESSED_PREFIX=processed/`

---

