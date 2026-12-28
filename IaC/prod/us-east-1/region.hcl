locals {
  region       = "us-east-1"
  region_short = "USE1"

  default_tags = {
    Region = local.region
  }
}
