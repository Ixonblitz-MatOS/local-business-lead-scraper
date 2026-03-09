"""Typed data models for lead scraping output."""

from __future__ import annotations

from pydantic import BaseModel, Field, HttpUrl


class BusinessLead(BaseModel):
    name: str = Field(min_length=1)
    category: str | None = None
    address: str | None = None
    phone: str | None = None
    website: HttpUrl | None = None
    email: str | None = None
    rating: float | None = None
    reviews: int | None = None
    source_url: HttpUrl | None = None


class ScrapeParams(BaseModel):
    query: str = Field(min_length=2)
    location: str = Field(min_length=2)
    limit: int = Field(default=100, ge=1, le=1_000)
    export: str = Field(default="csv")
