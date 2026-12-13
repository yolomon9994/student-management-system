resource "docker_image" "student_app" {
  name = var.image_name
  build {
    context = ".."
  }
}

resource "docker_container" "student_app" {
  name  = var.container_name
  image = docker_image.student_app.image_id
  ports {
    internal = 5000
    external = var.host_port
  }
}
