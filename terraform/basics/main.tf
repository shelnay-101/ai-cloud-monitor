resource "terraform_data" "monitor" {
  input = {
    name        = var.project_name
    environment = var.environment
    port        = var.app_port
  }
}