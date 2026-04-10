variable "service" {
  description = "The name of the service."
  type        = string
  default     = "awsbackend"
}

variable "region" {
  description = "The AWS region to deploy resources. e.g. us-east-1"
  type        = string
  default     = "us-east-1"
}

variable "tags" {
  description = "The tags to apply to the S3 bucket."
  type        = map(string)
  default = {
    Environment = "development",
    Terraform   = "true",
    Purpose     = "modules",
  }
}