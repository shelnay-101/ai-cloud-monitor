output "monitor_config" {
  description = "Monitoring configuration"
  value       = terraform_data.monitor.output
}

output "application_url" {
  description = "Configured application URL"
  value       = "http://localhost:${var.app_port}"
}