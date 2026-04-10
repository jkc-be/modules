variable "region" {
  description = "The AWS region to deploy resources. e.g. us-east-1"
  default = "us-east-1"
}

variable "tags" {
  description = "The tags to apply to the S3 bucket."
  type        = map(string)
  default = {
    Environment = "development",
    Terraform   = "true",
    Purpose     = "statefile",
  }
}