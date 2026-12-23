output "vpc_id" {
  value = aws_vpc.this.id
}
output "public_subnet_id" {
  value = aws_subnet.public.id
}
output "bucket_name" {
  value = aws_s3_bucket.lab.bucket
}
output "iam_role_name" {
  value = aws_iam_role.app.name
}
output "instance_id" {
  value = aws_instance.app.id
}
