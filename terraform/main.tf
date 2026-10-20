terraform {
  required_version = ">= 1.5.0"
  required_providers {
    local = {
      source  = "hashicorp/local"
      version = "~> 2.4"
    }
  }
}

provider "local" {}

variable "canary_weight" {
  type        = number
  default     = 10
  description = "Percentage of traffic routed to canary deployment (0-100)"
}

variable "primary_weight" {
  type        = number
  default     = 90
  description = "Percentage of traffic routed to primary deployment (0-100)"
}

resource "local_file" "nginx_canary_config" {
  content = templatefile("${path.module}/modules/traffic_router/nginx.conf.tmpl", {
    primary_weight = var.primary_weight
    canary_weight  = var.canary_weight
  })
  filename = "${path.module}/generated_nginx.conf"
}

output "routing_status" {
  value = "Nginx routing active: Primary (${var.primary_weight}%) -> Canary (${var.canary_weight}%)"
}