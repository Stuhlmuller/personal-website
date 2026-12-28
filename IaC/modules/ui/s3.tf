resource "aws_s3_bucket" "my_website" {
  bucket = "rstuhlmuller-s3-use1-personal-site"
}

locals {
  mime_types = {
    ".html" = "text/html"
    ".css"  = "text/css"
    ".js"   = "application/javascript"
    ".ico"  = "image/vnd.microsoft.icon"
    ".jpeg" = "image/jpeg"
    ".png"  = "image/png"
    ".svg"  = "image/svg+xml"
  }
}

resource "aws_s3_object" "my_website" {
  for_each     = fileset("../my_website/", "**")
  bucket       = aws_s3_bucket.my_website.bucket
  key          = "my_website/${each.value}"
  source       = "../my_website//${each.value}"
  content_type = lookup(local.mime_types, try(regex("\\.[^.]+$", each.value), ""), null)
  etag         = filemd5("../my_website/${each.value}")
}


resource "aws_cloudfront_origin_access_control" "my_website" {
  name                              = "my_website"
  origin_access_control_origin_type = "s3"
  signing_behavior                  = "always"
  signing_protocol                  = "sigv4"
}

resource "aws_s3_bucket_versioning" "website" {
  bucket = aws_s3_bucket.my_website.id

  versioning_configuration {
    status = "Enabled"
  }
}

resource "aws_s3_bucket_lifecycle_configuration" "website" {
  bucket = aws_s3_bucket_versioning.website.bucket

  rule {
    id     = "website-history"
    status = "Enabled"

    filter {
      prefix = "my-website/"
    }

    noncurrent_version_expiration {
      noncurrent_days           = 1
      newer_noncurrent_versions = 5
    }

    expiration {
      expired_object_delete_marker = true
    }

    abort_incomplete_multipart_upload {
      days_after_initiation = 7
    }
  }
}
