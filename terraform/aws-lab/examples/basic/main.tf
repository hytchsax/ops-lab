terraform {
  required_version = ">= 1.5.0"
  required_providers {
    aws = { source = "hashicorp/aws", version = ">= 5.0" }
  }
}

provider "aws" {
  region = "ca-central-1"
  # Credentials come from your own environment; none are stored in this repo.
}

module "lab" {
  source = "../../"

  ami_id           = "ami-00000000000000000" # replace with a real AMI for your region
  bucket_suffix    = "changeme"
  allowed_ssh_cidr = "203.0.113.10/32" # replace with your IP
}
