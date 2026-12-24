output "bucket_name" {
  value = aws_s3_bucket.models.bucket
}

output "policy_arn" {
  value = aws_iam_policy.read_models.arn
}
