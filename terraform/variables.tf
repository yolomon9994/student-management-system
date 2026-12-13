variable "image_name" {
  description = "Docker image used by the student application"
  type        = string
  default     = "student-management:latest"
}

variable "container_name" {
  description = "Name of the application container"
  type        = string
  default     = "student-management-terraform"
}

variable "host_port" {
  description = "Port exposed on the Windows host"
  type        = number
  default     = 5001
}
