from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime
from enum import Enum

class RiskLevel(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

class EventType(str, Enum):
    WEATHER = "weather"
    GEOPOLITICAL = "geopolitical"
    ECONOMIC = "economic"
    OPERATIONAL = "operational"
    NATURAL_DISASTER = "natural_disaster"
    TRADE_POLICY = "trade_policy"

class GlobalEvent(BaseModel):
    id: str
    title: str
    description: str
    event_type: EventType
    location: str
    coordinates: Optional[Dict[str, float]] = None
    severity: RiskLevel
    impact_score: float = Field(ge=0, le=10)
    timestamp: datetime
    source: str
    affected_regions: List[str] = []
    keywords: List[str] = []

class Supplier(BaseModel):
    id: str
    name: str
    location: str
    coordinates: Optional[Dict[str, float]] = None
    industry: str
    financial_rating: str
    risk_score: float = Field(ge=0, le=10)
    capacity_utilization: float = Field(ge=0, le=100)
    compliance_status: str
    last_updated: datetime
    key_products: List[str] = []
    alternative_suppliers: List[str] = []

class ShippingRoute(BaseModel):
    id: str
    origin: str
    destination: str
    route_type: str  # sea, air, land, rail
    distance_km: float
    avg_transit_time_days: float
    current_congestion_level: RiskLevel
    fuel_cost_per_km: float
    reliability_score: float = Field(ge=0, le=10)
    alternative_routes: List[str] = []

class DisruptionPrediction(BaseModel):
    id: str
    prediction_type: str
    affected_area: str
    probability: float = Field(ge=0, le=1)
    severity: RiskLevel
    estimated_impact_days: int
    confidence_score: float = Field(ge=0, le=1)
    predicted_date: datetime
    affected_suppliers: List[str] = []
    affected_routes: List[str] = []
    mitigation_suggestions: List[str] = []

class SupplyChainAlert(BaseModel):
    id: str
    alert_type: str
    severity: RiskLevel
    title: str
    description: str
    affected_entities: List[str]
    recommended_actions: List[str]
    created_at: datetime
    expires_at: Optional[datetime] = None
    acknowledged: bool = False

class MitigationStrategy(BaseModel):
    id: str
    strategy_type: str
    title: str
    description: str
    implementation_cost: float
    expected_roi: float
    implementation_time_weeks: int
    risk_reduction_percentage: float = Field(ge=0, le=100)
    applicable_scenarios: List[str] = []
    priority_score: float = Field(ge=0, le=10)

class DashboardMetrics(BaseModel):
    total_suppliers: int
    active_routes: int
    current_alerts: int
    avg_risk_score: float
    supply_chain_health_score: float = Field(ge=0, le=100)
    cost_optimization_potential: float
    last_updated: datetime
    regional_risk_breakdown: Dict[str, float] = {}
    top_risks: List[str] = []
