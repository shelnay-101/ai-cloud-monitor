variable "project_name" {
  description = "Name of the monitoring project"
  type        = string
  default     = "ai-cloud-monitor"
}

variable "environment" {
  description = "Deployment environment"
  type        = string
  default     = "development"
}

variable "app_port" {
  description = "Application port"
  type        = number
  default     = 8002
}