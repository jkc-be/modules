// modules

// ------------------------------
// Partial configuration. The other settings (e.g., bucket, region)
// will be passed in from a file via -backend-config arguments
terraform {
  required_providers {
    // https://registry.terraform.io/providers/hashicorp/random/latest
    random = {
      source  = "hashicorp/random"
      version = "~> 3.6.0"
    }
    // https://registry.terraform.io/providers/hashicorp/aws/latest
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.36.0"
    }
  }
  // configure the remote backend
  // specify the key where the state file will be stored
  // bucked is passed in from a file via -backend-config arguments to 'terraform init'
  backend "s3" {
    key = "${var.service}/terraform.tfstate"
  }
}

// configure the AWS provider
provider "aws" {
  region = var.region
}
