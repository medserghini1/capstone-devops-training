terraform {
  required_providers {
    kubernetes = {
      source  = "hashicorp/kubernetes"
      version = "~> 2.30"
    }
  }
}

provider "kubernetes" {
  config_path    = "~/.kube/config"
  config_context = "kind-devops"
}

module "namespace" {
  source = "./modules/namespace"
  name   = var.namespace
}

moved {
  from = kubernetes_namespace.app
  to   = module.namespace.kubernetes_namespace.this
}

resource "kubernetes_config_map" "app" {
  metadata {
    name      = "api-config"
    namespace = module.namespace.name
  }

  data = {
    LOG_LEVEL = "info"
  }
}
