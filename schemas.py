"""
Database Schemas for Perfume Lab

Each Pydantic model represents a collection in MongoDB.
Collection name is the lowercase of the class name (e.g., Ingredient -> "ingredient").
"""

from pydantic import BaseModel, Field
from typing import Optional, List

# Core entities

class Ingredient(BaseModel):
    """
    Raw material used in formulas
    Collection: ingredient
    """
    name: str = Field(..., description="Ingredient name")
    category: Optional[str] = Field(None, description="Category (aroma chemical, essential oil, absolute, etc.)")
    supplier: Optional[str] = Field(None, description="Supplier or brand")
    cas: Optional[str] = Field(None, description="CAS number")
    ifra_limit_percent: Optional[float] = Field(None, ge=0, le=100, description="IFRA limit in percent where applicable")
    stock_g: Optional[float] = Field(None, ge=0, description="Stock on hand in grams")
    density_g_ml: Optional[float] = Field(None, gt=0, description="Density in g/mL if known")
    cost_per_kg: Optional[float] = Field(None, ge=0, description="Cost per kilogram in your currency")

class Solvent(BaseModel):
    """
    Solvent used for dilution or compounding
    Collection: solvent
    """
    name: str = Field(..., description="Solvent name (e.g., Ethanol 95%, DPG)")
    type: Optional[str] = Field(None, description="Type or grade")
    purity_percent: Optional[float] = Field(None, ge=0, le=100, description="Purity percentage")
    stock_ml: Optional[float] = Field(None, ge=0, description="Stock on hand in milliliters")

class FormulaComponent(BaseModel):
    ingredient_id: str = Field(..., description="Referenced ingredient _id as string")
    percent: float = Field(..., ge=0, le=100, description="Percentage of this component in concentrate")

class Formula(BaseModel):
    """
    A perfume concentrate formula (before solvent)
    Collection: formula
    """
    name: str = Field(..., description="Formula name")
    description: Optional[str] = Field(None, description="Notes or description")
    components: List[FormulaComponent] = Field(default_factory=list, description="List of ingredient components with percentages")

class Batch(BaseModel):
    """
    A produced batch from a formula
    Collection: batch
    """
    code: str = Field(..., description="Batch code or identifier")
    formula_id: str = Field(..., description="Referenced formula _id as string")
    size_ml: float = Field(..., gt=0, description="Batch size in milliliters")
    solvent_id: Optional[str] = Field(None, description="Referenced solvent _id as string")
    notes: Optional[str] = Field(None, description="Production notes")
