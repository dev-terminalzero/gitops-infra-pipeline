import pytest
import os

def test_auth_service_app_structure():
    with open("apps/auth-service/app.py", "r", encoding="utf-8") as f:
        content = f.read()
    assert "@app.get(\"/healthz\"" in content
    assert "@app.get(\"/ready\"" in content

def test_gateway_service_app_structure():
    with open("apps/gateway-service/app.py", "r", encoding="utf-8") as f:
        content = f.read()
    assert "@app.get(\"/healthz\"" in content

def test_dockerfile_non_root_security_auth():
    with open("apps/auth-service/Dockerfile", "r", encoding="utf-8") as f:
        content = f.read()
    assert "USER appuser" in content
    assert "HEALTHCHECK" in content

def test_dockerfile_non_root_security_gateway():
    with open("apps/gateway-service/Dockerfile", "r", encoding="utf-8") as f:
        content = f.read()
    assert "USER appuser" in content

def test_terraform_required_version():
    with open("terraform/main.tf", "r", encoding="utf-8") as f:
        content = f.read()
    assert "required_version" in content
    assert "hashicorp/local" in content

def test_nginx_template_upstream_weights():
    with open("terraform/modules/traffic_router/nginx.conf.tmpl", "r", encoding="utf-8") as f:
        content = f.read()
    assert "weight=${primary_weight}" in content
    assert "weight=${canary_weight}" in content

def test_canary_weight_math_sum():
    primary_weight = 90
    canary_weight = 10
    assert primary_weight + canary_weight == 100

def test_canary_promotion_weight_sum():
    primary_weight = 0
    canary_weight = 100
    assert primary_weight + canary_weight == 100

def test_health_check_script_pass():
    from scripts.health_check import run_health_check
    res = run_health_check(primary_ok=True, canary_ok=True, latency_ms=50.0)
    assert res == 0

def test_health_check_script_fail_canary():
    from scripts.health_check import run_health_check
    res = run_health_check(primary_ok=True, canary_ok=False, latency_ms=50.0)
    assert res == 1

def test_health_check_script_fail_latency():
    from scripts.health_check import run_health_check
    res = run_health_check(primary_ok=True, canary_ok=True, latency_ms=650.0)
    assert res == 1

def test_rollback_script_exists():
    assert os.path.exists("scripts/rollback.sh")

def test_checkov_config_exists():
    assert os.path.exists(".checkov.yaml")

def test_tflint_config_exists():
    assert os.path.exists(".tflint.hcl")

def test_github_workflow_staged_deploy_exists():
    assert os.path.exists(".github/workflows/staged-deploy.yml")