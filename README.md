# Production-Grade AWS EKS Infrastructure & CI/CD Automation

A DevOps portfolio project demonstrating containerization, Kubernetes orchestration, Jenkins CI/CD automation, Infrastructure as Code with Terraform, and monitoring with Prometheus and Grafana.

> **Implementation status:** The application and CI/CD workflow have been implemented and tested locally using Docker, Minikube, and Jenkins. AWS infrastructure has been designed using Terraform and validated with a plan. AWS EKS deployment is currently pending resolution of an AWS Organizations Service Control Policy (SCP) restriction.

## Project Overview

This project simulates a banking application deployment platform with separate development, QA, and production environments.

The platform demonstrates how DevOps engineers can automate application builds, perform container-based testing, deploy applications to Kubernetes, manage environment-specific configurations, and monitor cluster and application metrics.

### Key Features

- Flask-based Banking REST API.
- Docker image creation and containerization.
- Jenkins CI/CD pipeline integrated with GitHub.
- Automated application health and API testing.
- Kubernetes deployments across Dev, QA, and Prod namespaces.
- Helm charts with environment-specific values.
- Kubernetes RBAC and least-privilege deployment permissions.
- Horizontal Pod Autoscaling (HPA).
- Prometheus and Grafana monitoring.
- Reusable Terraform modules for AWS VPC, IAM, ECR, and EKS.

## Architecture

```mermaid
flowchart TB
    DEV[Developer] --> GIT[GitHub Repository]
    GIT --> J[Jenkins CI/CD]
    J --> VERIFY[Verify Application]
    VERIFY --> BUILD[Build Docker Image]
    BUILD --> TEST[Test API and Health Endpoint]
    TEST --> MIN[Minikube Kubernetes Cluster]
    MIN --> NS[Dev Namespace]
    NS --> API[Banking API Deployment]
    API --> HPA[Horizontal Pod Autoscaler]

    MIN --> PROM[Prometheus]
    PROM --> GRAF[Grafana Dashboards]

    TF[Terraform] -. Infrastructure Design .-> AWS[AWS VPC / IAM / ECR / EKS]
```

**Current implementation:** The Jenkins pipeline builds and tests the Docker image, then deploys it to the local Minikube Dev namespace. The AWS infrastructure portion is designed and Terraform-validated but not deployed.

## Technology Stack

| Category | Technologies |
|---|---|
| Application | Python, Flask |
| Containerization | Docker, Docker Compose |
| CI/CD | Jenkins, GitHub |
| Orchestration | Kubernetes, Minikube |
| Package Management | Helm |
| Infrastructure as Code | Terraform |
| Cloud Platform | AWS |
| Container Registry | Amazon ECR (designed) |
| Kubernetes Platform | Amazon EKS (designed) |
| Monitoring | Prometheus, Grafana |
| Operating Environment | Windows, PowerShell |

## Application Details

The project includes a Flask-based Banking API.

| Endpoint | Description |
|---|---|
| `/` | Application information and environment |
| `/health` | Application health check |
| `/api/accounts` | Returns simulated banking account data |

The API includes sample Savings and Current account records for demonstration purposes. It does not connect to a real banking system or process financial transactions.

## CI/CD Pipeline

The Jenkins pipeline is defined in the root `Jenkinsfile`.

### Pipeline Stages

1. **Checkout:** Retrieves application source code from GitHub.
2. **Verify Application:** Checks the required application files.
3. **Get Git Commit ID:** Generates a short Git commit identifier for image tagging.
4. **Build Docker Image:** Builds the application image using the build number and Git commit ID.
5. **Test Application:** Tests `/health` and `/api/accounts`.
6. **Deploy to Minikube Dev:** Transfers the image into Minikube, updates the Kubernetes Deployment, and waits for rollout completion.

### Image Tagging

Images are tagged using:

- Jenkins build number.
- Short Git commit hash.

Example:

```text
banking-api:6
banking-api:c26807f
```

This supports traceability between application source code, Jenkins builds, and deployed container images.

## Kubernetes Implementation

The project uses a single local Minikube cluster with three namespaces:

| Namespace | Purpose |
|---|---|
| `dev` | Development and CI/CD deployments |
| `qa` | Testing environment |
| `prod` | Production-like environment |

Kubernetes features implemented:

- Deployments and ClusterIP Services.
- ConfigMaps and Secrets for environment configuration.
- Readiness and liveness probes.
- CPU and memory requests and limits.
- Horizontal Pod Autoscaling.
- Namespace isolation.
- ServiceAccount, Role, and RoleBinding for Jenkins.

### Jenkins RBAC

Jenkins uses a dedicated ServiceAccount named `jenkins-deployer`.

Its Role is restricted to the Dev namespace and permits only the required Deployment, ReplicaSet, and Pod operations.

It does not have unrestricted cluster administrator permissions or production deployment permissions.

## Helm Deployment

The Helm chart is located in:

```text
banking-api/
├── Chart.yaml
├── values.yaml
├── values-dev.yaml
├── values-qa.yaml
├── values-prod.yaml
└── templates/
    ├── deployment.yaml
    ├── service.yaml
    ├── hpa.yaml
    ├── ingress.yaml
    ├── httproute.yaml
    └── serviceaccount.yaml
```

Environment-specific configuration is maintained through separate values files.

The project includes different replica and autoscaling configurations for development, QA, and production-like deployments.

## Monitoring and Observability

Prometheus and Grafana are deployed in the `monitoring` namespace.

### Prometheus

Collects application and Kubernetes metrics, including:

- Container CPU and memory usage.
- Node CPU and memory utilization.
- Kubernetes pod status.
- HPA replica information.
- Prometheus target health.

### Grafana

Dashboards visualize:

- Prometheus target health.
- Banking API CPU and memory usage.
- Running pods in Dev.
- HPA current and maximum replicas.
- Cluster CPU and memory usage.
- Node CPU and memory utilization.
- Total Kubernetes pods.

Grafana alerting was intentionally left out of the current implementation.

## Terraform Infrastructure Design

Terraform configuration is organized into reusable modules.

```text
terraform/
├── environments/
│   ├── dev/
│   ├── qa/
│   └── prod/
├── modules/
│   ├── vpc/
│   ├── iam/
│   ├── ecr/
│   └── eks/
└── architecture-backup/
```

The intended AWS architecture includes:

- VPC with public and private subnets.
- Internet Gateway and routing configuration.
- IAM roles and policy attachments for EKS.
- Amazon ECR repository with image scanning and lifecycle policy.
- Amazon EKS cluster and managed node group.

The intended design uses one shared EKS cluster with separate Dev, QA, and Prod Kubernetes namespaces.

### Terraform Validation

The Dev Terraform configuration was formatted, validated, and reviewed using a Terraform plan.

The reviewed plan showed:

- 16 resources to add.
- 0 resources to change.
- 0 resources to destroy.

Six existing IAM resources are already tracked in Terraform state.

**AWS deployment has not been performed.** An explicit AWS Organizations SCP denial currently blocks ECR operations. The AWS infrastructure plan also requires further networking and cost review before deployment, particularly private worker-node connectivity and NAT Gateway or VPC endpoint requirements.

No EKS cluster, VPC, or ECR repository has been created by this project.

## Local Setup and Execution

### Prerequisites

Install the following tools:

- Git
- Python 3.11+
- Docker Desktop
- kubectl
- Minikube
- Helm
- Jenkins
- Terraform

### 1. Clone the repository

```powershell
git clone https://github.com/rrohit0/aws-eks-banking.git

cd aws-eks-banking
```

### 2. Run the application locally

```powershell
cd app

python -m pip install -r requirements.txt

python app.py
```

Open:

```text
http://localhost:5000
http://localhost:5000/health
http://localhost:5000/api/accounts
```

### 3. Build the Docker image

From the project root:

```powershell
docker build -t banking-api:local ./app
```

Run:

```powershell
docker run -d `
  --name banking-api `
  -p 5000:5000 `
  banking-api:local
```

### 4. Start Minikube

```powershell
minikube start

kubectl get nodes
```

### 5. Verify Kubernetes resources

```powershell
kubectl get namespaces

kubectl get pods -n dev

kubectl get deployments -n dev

kubectl get hpa -n dev
```

### 6. Verify Helm releases

```powershell
helm list -A
```

### 7. Access Grafana

Start port forwarding:

```powershell
kubectl port-forward svc/grafana -n monitoring 3000:80
```

Open:

```text
http://localhost:3000
```

The local Grafana configuration uses a Kubernetes Secret reference for administrator credentials. Configure the `grafana-admin` Secret before using that values file for a fresh Helm installation.

## Repository Structure

```text
aws-eks-banking/
│
├── app/
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
│
├── banking-api/
│   ├── templates/
│   ├── values.yaml
│   ├── values-dev.yaml
│   ├── values-qa.yaml
│   └── values-prod.yaml
│
├── jenkins/
│   └── Dockerfile
│
├── kubernetes/
│   ├── jenkins-rbac/
│   ├── configmap.yaml
│   ├── deployment.yaml
│   ├── hpa.yaml
│   └── service.yaml
│
├── monitoring/
│   ├── grafana-values.yaml
│   └── prometheus-values.yaml
│
├── terraform/
│   ├── environments/
│   ├── modules/
│   └── architecture-backup/
│
├── docs/
├── docker-compose.yml
├── Jenkinsfile
└── .gitignore
```

## Security Considerations

- Kubernetes RBAC follows the principle of least privilege.
- Kubernetes credentials and kubeconfig files should not be committed to Git.
- Terraform state and variable files are excluded from Git.
- Grafana credentials are configured through a Kubernetes Secret reference rather than a hardcoded password.
- Jenkins Docker socket access is highly privileged and intended only for this local demonstration.
- The sample banking data is simulated and contains no real customer information.

## Future Improvements

- Resolve AWS Organizations SCP restrictions.
- Complete AWS networking and cost review.
- Deploy the Terraform-managed VPC, ECR, and EKS infrastructure after explicit approval.
- Configure secure EKS worker-node connectivity.
- Integrate Jenkins with Amazon ECR and Amazon EKS.
- Configure Grafana alerting and notification channels.
- Introduce production-grade secrets management.
- Add automated application unit and integration tests.
- Add ingress, TLS, and external access configuration.

## Learning Outcomes

This project demonstrates practical experience with:

- CI/CD pipeline design and troubleshooting.
- Docker image builds and container testing.
- Kubernetes deployments, services, namespaces, and RBAC.
- Helm-based application configuration.
- Horizontal Pod Autoscaling.
- Prometheus metric collection and Grafana dashboards.
- Terraform modules, state management, and infrastructure planning.
- AWS infrastructure architecture and deployment constraints.

---

**Author:** Rohit Rathod

**GitHub Repository:** https://github.com/rrohit0/aws-eks-banking
