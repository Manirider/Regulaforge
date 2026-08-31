from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any
from uuid import UUID, uuid4

from regulaforge.ml.domain.enums import (
    DriftStatus,
    FeatureType,
    MetricType,
    ModelStatus,
    ModelType,
    TaskType,
)


@dataclass
class Feature:
    name: str
    feature_type: FeatureType
    description: str = ""
    feature_group: str = "default"
    source: str = "raw"
    nullable: bool = False
    encoding: dict[str, Any] | None = None


@dataclass
class FeatureSet:
    id: UUID = field(default_factory=uuid4)
    name: str = ""
    features: list[Feature] = field(default_factory=list)
    target_column: str = "target"
    task_type: TaskType = TaskType.RISK_CLASSIFICATION
    created_at: datetime = field(default_factory=datetime.utcnow)
    version: int = 1


@dataclass
class HyperparameterSpace:
    name: str
    param_name: str
    param_type: str  # "int", "float", "categorical"
    low: float | None = None
    high: float | None = None
    choices: list[Any] | None = None
    log: bool = False


@dataclass
class HyperparameterSuggestion:
    params: dict[str, Any] = field(default_factory=dict)
    score: float = 0.0
    trial_number: int = 0


@dataclass
class ExperimentMetric:
    metric_type: MetricType
    value: float
    std: float | None = None


@dataclass
class Experiment:
    id: UUID = field(default_factory=uuid4)
    name: str = ""
    model_type: ModelType = ModelType.XGBOOST
    task_type: TaskType = TaskType.RISK_CLASSIFICATION
    hyperparameters: dict[str, Any] = field(default_factory=dict)
    metrics: list[ExperimentMetric] = field(default_factory=list)
    best_score: float = 0.0
    best_params: dict[str, Any] = field(default_factory=dict)
    n_trials: int = 0
    status: str = "pending"
    mlflow_run_id: str | None = None
    created_at: datetime = field(default_factory=datetime.utcnow)
    completed_at: datetime | None = None


@dataclass
class CVResult:
    fold: int
    metrics: dict[str, float] = field(default_factory=dict)
    train_score: float = 0.0
    val_score: float = 0.0
    n_train_samples: int = 0
    n_val_samples: int = 0


@dataclass
class EvaluationResult:
    accuracy: float = 0.0
    precision: float = 0.0
    recall: float = 0.0
    f1_score: float = 0.0
    auc_roc: float = 0.0
    log_loss: float = 0.0
    confusion_matrix: list[list[int]] | None = None
    classification_report: dict[str, Any] | None = None
    per_class_metrics: dict[str, dict[str, float]] | None = None
    threshold_metrics: dict[str, list[float]] | None = None
    additional_metrics: dict[str, float] = field(default_factory=dict)


@dataclass
class ModelArtifact:
    id: UUID = field(default_factory=uuid4)
    name: str = ""
    model_type: ModelType = ModelType.XGBOOST
    task_type: TaskType = TaskType.RISK_CLASSIFICATION
    version: int = 1
    status: ModelStatus = ModelStatus.STAGING
    mlflow_run_id: str | None = None
    mlflow_model_uri: str | None = None
    feature_set_id: UUID | None = None
    hyperparameters: dict[str, Any] = field(default_factory=dict)
    metrics: dict[str, float] = field(default_factory=dict)
    feature_importance: dict[str, float] | None = None
    training_duration_seconds: float = 0.0
    training_date: datetime = field(default_factory=datetime.utcnow)
    dataset_hash: str | None = None
    experiment_id: UUID | None = None
    tags: dict[str, str] = field(default_factory=dict)


@dataclass
class SHAPExplanation:
    feature_names: list[str] = field(default_factory=list)
    shap_values: list[list[float]] | None = None
    base_value: float = 0.0
    expected_value: float = 0.0
    feature_importance: dict[str, float] = field(default_factory=dict)
    top_features: list[tuple[str, float]] = field(default_factory=list)


@dataclass
class LIMEExplanation:
    feature_names: list[str] = field(default_factory=list)
    feature_weights: dict[str, float] = field(default_factory=dict)
    prediction: float = 0.0
    confidence: float = 0.0
    top_features: list[tuple[str, float]] = field(default_factory=list)
    intercept: float = 0.0


@dataclass
class DriftReport:
    feature_name: str
    drift_score: float
    p_value: float
    status: DriftStatus
    reference_stats: dict[str, float] | None = None
    current_stats: dict[str, float] | None = None


@dataclass
class MonitorReport:
    id: UUID = field(default_factory=uuid4)
    model_id: UUID = field(default_factory=uuid4)
    model_version: int = 1
    overall_status: DriftStatus = DriftStatus.NO_DRIFT
    feature_drift_reports: list[DriftReport] = field(default_factory=list)
    data_drift_score: float = 0.0
    concept_drift_score: float = 0.0
    prediction_drift_score: float = 0.0
    accuracy_drift: float = 0.0
    sample_size: int = 0
    timestamp: datetime = field(default_factory=datetime.utcnow)
    alert_triggered: bool = False


@dataclass
class RetrainingJob:
    id: UUID = field(default_factory=uuid4)
    model_id: UUID = field(default_factory=uuid4)
    trigger_reason: str = "scheduled"
    status: str = "pending"
    new_model_id: UUID | None = None
    metrics_before: dict[str, float] | None = None
    metrics_after: dict[str, float] | None = None
    started_at: datetime | None = None
    completed_at: datetime | None = None
    error_message: str | None = None
    created_at: datetime = field(default_factory=datetime.utcnow)
