resource "aws_s3_bucket" "models" {
  bucket = "capstone-models"
}

resource "aws_iam_policy" "read_models" {
  name = "read-models"
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect   = "Allow"
      Action   = ["s3:GetObject"]
      Resource = "${aws_s3_bucket.models.arn}/${var.models_prefix}/*"
    }]
  })
}
