config {
  format = "compact"
  plugin_dir = "~/.tflint.d/plugins"
}
rule "terraform_module_pinned_source" {
  enabled = true
}