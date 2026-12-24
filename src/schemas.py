from __future__ import annotations

from typing import List, Literal, Optional

from pydantic import BaseModel, ConfigDict, Field


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


class FeedbackItem(StrictModel):
    id: str = Field(description="Unique identifier for the feedback item")
    source: Literal["app_store", "play_store", "reddit", "youtube", "blog", "social", "other"] = Field(
        description="Public source type"
    )
    date: Optional[str] = Field(default=None, description="Date if known, else null")
    group_type: Optional[str] = Field(default=None, description="trip/flatmates/couple/colleagues/family/other if known")
    text: str = Field(description="Raw feedback text")
    url_or_note: Optional[str] = Field(default=None, description="Public URL or collection note")


class ThemeLabel(StrictModel):
    theme_id: str = Field(description="Short stable theme id like T1")
    theme_name: str = Field(description="Short theme name")
    description: str = Field(description="What the theme means")
    journey_stage: Literal["add_expense", "reminder", "check_balance", "settle", "confirm", "other"] = Field(
        description="Where in the settlement journey this theme appears"
    )
    sentiment: Literal["negative", "neutral", "positive", "mixed"] = Field(description="Overall sentiment")
    settlement_impact_hypothesis: str = Field(description="How this theme may affect 7-day full settlement")
    confidence_0_1: float = Field(ge=0, le=1, description="Confidence from 0 to 1")


class ItemAnalysis(StrictModel):
    item_id: str = Field(description="Feedback item id")
    themes: List[str] = Field(default_factory=list, description="Theme ids or short theme names")
    user_role: Literal["payer", "ower", "both", "unknown"] = Field(default="unknown", description="Role implied by text")
    group_type: Literal["trip", "flatmates", "couple", "colleagues", "family", "other", "unknown"] = Field(
        default="unknown", description="Group context"
    )
    amount_band: Literal["low", "medium", "high", "unknown"] = Field(default="unknown", description="Amount band if implied")
    settles_fast_signal: Literal["fast", "slow", "unknown", "na"] = Field(
        default="unknown", description="Signal about settling within 7 days"
    )
    pain_point: str = Field(description="Main blocker/behavior observed")
    quote: str = Field(description="Short verbatim evidence fragment from the text")
    confidence_0_1: float = Field(ge=0, le=1, default=0.5, description="Confidence from 0 to 1")


class OpportunityArea(StrictModel):
    name: str = Field(description="Opportunity area name")
    affected_metric_step: str = Field(description="Which metric/funnel step is affected")
    evidence_count: int = Field(ge=0, description="Number of supporting feedback items")
    why_it_matters: str = Field(description="Why this can affect 7-day settlement")
    confidence_0_1: float = Field(ge=0, le=1, description="Confidence from 0 to 1")
    sample_quotes: List[str] = Field(default_factory=list, description="Short supporting quotes")


class DiscoverySynthesis(StrictModel):
    themes: List[ThemeLabel] = Field(default_factory=list, description="Identified themes")
    opportunity_areas: List[OpportunityArea] = Field(default_factory=list, description="Ranked opportunity areas")
    segments: List[str] = Field(default_factory=list, description="Segments/personas/group patterns")
    unknowns_and_biases: List[str] = Field(default_factory=list, description="Biases, missing evidence, unknowns")
    recommended_focus: str = Field(description="Single highest-potential focus with rationale")


class ExtractedExpense(StrictModel):
    group_type: Literal["Trip", "Flatmates", "Couple", "Colleagues", "Family", "Other", "Unknown"] = "Unknown"
    description: str = ""
    total_amount: Optional[float] = Field(default=None, ge=0, description="Total amount in INR if stated")
    participant_count: Optional[int] = Field(default=None, ge=1, le=100, description="Number of participants if stated")
    who_paid_initially: str = "Unknown"
    individual_shares: List[str] = Field(default_factory=list, description="Share lines like 'Me: 1250'")
    external_payment_made: Literal["Yes", "No", "Not sure"] = "Not sure"
    current_payment_status: Literal["Unsettled", "Partially settled", "Settled (all paid/recorded)", "Not sure / needs review"] = "Not sure / needs review"
    extra_context: str = ""
    missing_fields: List[str] = Field(default_factory=list, description="Fields that were missing/ambiguous in the note")


class MVPOutput(StrictModel):
    expense_status: Literal["settled", "partially_settled", "unsettled", "needs_review"] = Field(
        description="Overall expense settlement status"
    )
    expense_accuracy: Literal["accurate", "needs_review", "unclear"] = Field(
        description="Whether the expense details add up / are consistent"
    )
    payment_status: Literal["settled", "partially_settled", "unsettled", "unknown"] = Field(
        description="Payment status based on provided information"
    )
    total_expense: float = Field(ge=0, description="Total expense amount in INR")
    settled_amount: float = Field(ge=0, description="Amount already settled/confirmed in INR")
    outstanding_amount: float = Field(ge=0, description="Outstanding amount in INR")
    settlement_readiness: Literal["ready", "not_ready", "needs_review"] = Field(
        description="Whether the expense is ready to be treated as fully settled"
    )
    discrepancies: List[str] = Field(default_factory=list, description="Potential discrepancies or contradictions found")
    missing_information: List[str] = Field(default_factory=list, description="Information needed before confirming settlement")
    recommendations: List[str] = Field(default_factory=list, description="Actions for the current user only; no nudging/contacting others")
    clarifying_questions: List[str] = Field(default_factory=list, description="Questions to ask when input is ambiguous")
    summary: str = Field(description="Plain-language summary for the user")
    confidence_0_1: float = Field(ge=0, le=1, default=0.5, description="Confidence from 0 to 1")
    safety_note: str = Field(
        default="This analysis does not move money, contact anyone, or change payments. It uses only the information you provided."
    )
