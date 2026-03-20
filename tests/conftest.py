"""Shared test fixtures for toil-tracker."""
import pytest
from toil_tracker.models import (
    ToilTask, ToilCategory, TaskFrequency, AutomationPotential,
)


@pytest.fixture
def daily_manual_task():
    return ToilTask(
        name="Manual deployments",
        category=ToilCategory.DEPLOYMENT,
        frequency=TaskFrequency.DAILY,
        duration_minutes=45,
        team_size=2,
        is_automatable=True,
        automation_potential=AutomationPotential.HIGH,
        automation_effort_hours=80,
    )


@pytest.fixture
def incident_task():
    return ToilTask(
        name="Restart stuck pods",
        category=ToilCategory.INCIDENT_RESPONSE,
        frequency=TaskFrequency.DAILY,
        duration_minutes=15,
        team_size=1,
        is_automatable=True,
        automation_potential=AutomationPotential.HIGH,
        automation_effort_hours=20,
    )


@pytest.fixture
def access_task():
    return ToilTask(
        name="User provisioning",
        category=ToilCategory.ACCESS_MANAGEMENT,
        frequency=TaskFrequency.DAILY,
        duration_minutes=20,
        team_size=1,
        is_automatable=True,
        automation_effort_hours=60,
    )


@pytest.fixture
def scaling_task():
    return ToilTask(
        name="DB scaling",
        category=ToilCategory.SCALING,
        frequency=TaskFrequency.WEEKLY,
        duration_minutes=60,
        team_size=1,
        is_automatable=True,
        automation_effort_hours=40,
    )


@pytest.fixture
def low_auto_task():
    return ToilTask(
        name="Compliance review",
        category=ToilCategory.MANUAL_INTERVENTION,
        frequency=TaskFrequency.WEEKLY,
        duration_minutes=120,
        team_size=1,
        is_automatable=False,
        automation_potential=AutomationPotential.LOW,
        automation_effort_hours=200,
    )


@pytest.fixture
def quick_roi_task():
    return ToilTask(
        name="Log cleanup",
        category=ToilCategory.DATA_MANAGEMENT,
        frequency=TaskFrequency.DAILY,
        duration_minutes=30,
        team_size=1,
        is_automatable=True,
        automation_potential=AutomationPotential.HIGH,
        automation_effort_hours=16,
    )


@pytest.fixture
def multi_person_task():
    return ToilTask(
        name="Cert renewal",
        category=ToilCategory.CERTIFICATE_ROTATION,
        frequency=TaskFrequency.MONTHLY,
        duration_minutes=120,
        team_size=3,
        is_automatable=True,
        automation_effort_hours=30,
    )


@pytest.fixture
def sample_inventory_yaml():
    return """tasks:
  - name: Manual deployments
    category: deployment
    frequency: daily
    duration_minutes: 45
    team_size: 2
    is_automatable: true
    automation_potential: high
    automation_effort_hours: 80
    owner: platform-team
    service: web-app
  - name: Log cleanup
    category: data_management
    frequency: weekly
    duration_minutes: 30
    team_size: 1
    is_automatable: true
    automation_potential: high
    automation_effort_hours: 16
"""
