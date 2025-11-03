provider "aws" {
  region = var.aws_region
}

resource "aws_s3_bucket" "models" {
  bucket = var.s3_bucket_name
  acl    = "private"
  tags = {
    Name = "seca-model-bucket"
  }
}

# ECS cluster
resource "aws_ecs_cluster" "seca" {
  name = "${var.project_name}-cluster"
}

# ECR repository for docker images
resource "aws_ecr_repository" "api_repo" {
  name = "${var.project_name}-api"
}

# (Further resources: task definition, service, iam roles, log groups - add per environment)
