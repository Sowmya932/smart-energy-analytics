variable "aws_region" {
  type    = string
  default = "us-east-1"
}

variable "project_name" {
  type    = string
  default = "seca"
}

variable "s3_bucket_name" {
  type    = string
  default = "seca-models-<your-unique-suffix>"
}
