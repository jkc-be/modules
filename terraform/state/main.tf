// terraform-aws-modules/s3-bucket/aws
// https://registry.terraform.io/modules/terraform-aws-modules/s3-bucket/aws/latest

// Create a random pet name to avoid conflicts with existing bucket names
resource "random_pet" "random_name" {
  length    = 2
  separator = ""
}

locals {
  // Ensure your 'tags' variable includes an 'environment' key for this to work.
  name = "statefile-${var.tags["Environment"]}-${random_pet.random_name.id}"
}

// Create an S3 bucket to store the Terraform state file
// https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/s3_bucket
module "s3_bucket" {
  source  = "terraform-aws-modules/s3-bucket/aws"
  version = "~> 4.1.0"

  bucket = local.name
  acl    = "private"

  control_object_ownership = true
  object_ownership         = "ObjectWriter"

  force_destroy = true

  versioning = {
    enabled = true
  }

  object_lock_configuration = {
    object_lock_enabled = "Enabled"
  }

  server_side_encryption_configuration = {
    rule = {
      apply_server_side_encryption_by_default = {
        sse_algorithm = "AES256"
      }
    }
  }

  tags = var.tags
}