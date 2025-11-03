output "s3_bucket" {
  value = aws_s3_bucket.models.bucket
}

output "ecr_repo" {
  value = aws_ecr_repository.api_repo.repository_url
}
