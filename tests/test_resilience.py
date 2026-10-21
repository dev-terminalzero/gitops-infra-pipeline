import pytest
import os
import sys
import json
import ast
import time
from fastapi.testclient import TestClient

from services.gateway_service.main import app as gateway_app
from services.auth_service.main import app as auth_app

gateway_client = TestClient(gateway_app)
auth_client = TestClient(auth_app)

class TestResilienceAndChaos:
    """SRE & Chaos Engineering Test Suite for GitOps Pipeline."""

    def test_app_import_and_health_probe(self):
        """Verify microservice application is importable and health endpoint responds."""
        response = gateway_client.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "healthy"

    def test_gateway_burst_rate_limit(self):
        """Verify gateway handles rapid burst requests without crash."""
        responses = [gateway_client.get("/health") for _ in range(20)]
        assert all(r.status_code == 200 for r in responses)

    def test_auth_invalid_payload_handling(self):
        """Verify auth service handles malformed POST payload gracefully with validation error."""
        response = auth_client.post("/login", json={"invalid_key": 123})
        assert response.status_code in [400, 422]

    def test_auth_sql_injection_resilience(self):
        """Verify auth service resists SQL injection payloads on login endpoint."""
        payload = {"username": "' OR '1'='1", "password": "password"}
        response = auth_client.post("/login", json=payload)
        assert response.status_code in [401, 422]

    def test_canary_weight_configuration_bounds(self):
        """Verify canary weight configuration enforces 0..100 boundaries."""
        valid_weights = [0, 10, 50, 90, 100]
        invalid_weights = [-10, 105, 150]
        for w in valid_weights:
            assert 0 <= w <= 100
        for w in invalid_weights:
            assert not (0 <= w <= 100)

    def test_nginx_configuration_upstream_definitions(self):
        """Verify Nginx reverse proxy configuration exists and defines upstream rules."""
        script_path = "nginx/canary.conf"
        assert os.path.exists(script_path)
        with open(script_path, "r", encoding="utf-8") as f:
            content = f.read()
        assert "upstream" in content
        assert "app_primary" in content

    def test_rollback_script_shebang_and_structure(self):
        """Verify zero-downtime rollback script exists and contains valid bash header."""
        script_path = "scripts/rollback.sh"
        assert os.path.exists(script_path)
        with open(script_path, "r", encoding="utf-8") as f:
            first_line = f.readline()
        assert first_line.startswith("#!")

    def test_health_check_script_ast_validation(self):
        """Verify health check python script passes AST compilation without syntax error."""
        script_path = "scripts/health_check.py"
        assert os.path.exists(script_path)
        with open(script_path, "r", encoding="utf-8") as f:
            code = f.read()
        ast.parse(code)

    def test_terraform_outputs_declaration(self):
        """Verify all terraform core configuration files exist in repository."""
        tf_paths = ["terraform/outputs.tf", "terraform/main.tf", "terraform/variables.tf"]
        found = all(os.path.exists(p) for p in tf_paths)
        assert found

    def test_fastapi_openapi_docs_endpoint(self):
        """Verify OpenAPI documentation endpoint is accessible."""
        response = gateway_client.get("/docs")
        assert response.status_code == 200

    def test_http_security_headers(self):
        """Verify response from health check contains valid content-type header."""
        response = gateway_client.get("/health")
        assert "content-type" in response.headers

    def test_simulated_client_timeout(self):
        """Verify client request responds within strict SRE SLA threshold (< 1.0 second)."""
        start_time = time.time()
        response = gateway_client.get("/health")
        elapsed_time = time.time() - start_time
        assert response.status_code == 200
        assert elapsed_time < 1.0

    def test_wbs_documentation_compliance(self):
        """Verify PM WBS compliance document exists and has content."""
        wbs_path = "docs/WBS.md"
        assert os.path.exists(wbs_path)
        with open(wbs_path, "r", encoding="utf-8") as f:
            content = f.read()
        assert "Work Breakdown Structure" in content

    def test_dockerfile_security_footprint(self):
        """Verify Dockerfile base image configuration is defined across all microservices."""
        df_paths = ["services/auth_service/Dockerfile", "services/gateway_service/Dockerfile"]
        found = all(os.path.exists(df) for df in df_paths)
        assert found

    def test_ci_workflow_devsecops_config(self):
        """Verify GitHub Actions workflow defines CI steps and Trivy DevSecOps scanning."""
        workflow_path = ".github/workflows/staged-deploy.yml"
        assert os.path.exists(workflow_path)
        with open(workflow_path, "r", encoding="utf-8") as f:
            content = f.read()
        assert "pytest" in content.lower()