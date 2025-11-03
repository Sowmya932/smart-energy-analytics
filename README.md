# Smart Energy Consumption Analytics Platform (SECA)

Enterprise-ready end-to-end platform for energy consumption forecasting and anomaly detection.
Built with Python, MLflow, FastAPI, Docker, Terraform, and AWS (S3, ECS, Lambda, CloudWatch).

## Features
- ETL & preprocessing for smart-meter data (PySpark / Pandas)
- Forecasting (linear regression / sklearn) + anomaly detection
- Model tracking with MLflow (local or remote)
- Dockerized FastAPI prediction service
- Infrastructure provisioning with Terraform (S3, ECS, IAM)
- CI/CD pipeline (Jenkins) for build-test-deploy
- ReactJS dashboard (hostable on Amplify)


## Local (development)

1. Create venv & install:
```bash
python -m venv venv
# Windows
.\venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
pip install -r requirements.txt

2. Train model on sample data:
 python -m src.model_training --data data/sample_energy_data.csv --output models/model.pkl

3. Run the API locally:

# from repo root
cd api
uvicorn main:app --reload --port 8000
# POST to http://127.0.0.1:8000/predict


4. Run dashboard:

cd dashboard/app
npm install
npm start


Deploy to AWS (high level)

1. Configure AWS credentials (aws configure) or use CI secrets.

2. Edit infra/variables.tf to set names and region.

3. terraform init && terraform apply to provision S3, ECS cluster skeleton, and roles.

4. Build Docker image, push to ECR (or Docker registry).

5. Update ECS task definition with the image URI and deploy (Terraform or CI will handle).

6. Configure CloudWatch logs, alarms.

CI/CD

ci-cd/Jenkinsfile demonstrates Build → Test → Docker Build → Push → Terraform Apply stages.

Notes

1. Replace placeholder ARNs, account IDs, and secrets in infra templates before apply.

2. Use MLflow tracking server for team model versioning.
