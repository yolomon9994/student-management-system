output "container_name" {
  value = docker_container.student_app.name
}

output "application_url" {
  value = "http://localhost:${var.host_port}"
}
