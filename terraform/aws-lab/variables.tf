variable "name" {
  type    = string
  default = "ops-lab"
}
variable "environment" {
  type    = string
  default = "lab"
}
variable "vpc_cidr" {
  type    = string
  default = "10.0.0.0/16"
}
variable "public_subnet_cidr" {
  type    = string
  default = "10.0.1.0/24"
}
variable "availability_zone" {
  type    = string
  default = "ca-central-1a"
}
variable "instance_type" {
  type    = string
  default = "t3.micro"
}
variable "ami_id" {
  type        = string
  description = "AMI ID for the lab EC2 instance (region-specific)."
}
variable "allowed_ssh_cidr" {
  type        = string
  default     = "203.0.113.10/32"
  description = "Replace with your own IP /32 before any real use."
}
variable "bucket_suffix" {
  type        = string
  description = "Unique suffix for the S3 bucket name."
}
