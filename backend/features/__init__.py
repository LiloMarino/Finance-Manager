"""Mapa único da API: cada domínio expõe seu router e é registrado aqui."""

from __future__ import annotations

from fastapi import FastAPI

from backend.core.dto import ERROR_RESPONSES
from backend.features.alert.router import router as alert_router
from backend.features.assets.router import router as assets_router
from backend.features.backup.router import router as backup_router
from backend.features.cash.router import router as cash_router
from backend.features.classification.router import router as classification_router
from backend.features.correlation.router import router as correlation_router
from backend.features.data_health.router import router as data_health_router
from backend.features.evolution.router import router as evolution_router
from backend.features.fixed_income.router import router as fixed_income_router
from backend.features.health.router import router as health_router
from backend.features.imports.router import router as imports_router
from backend.features.income.router import router as income_router
from backend.features.market.router import router as market_router
from backend.features.operations.router import router as operations_router
from backend.features.performance.router import router as performance_router
from backend.features.portfolio.router import router as portfolio_router
from backend.features.rebalance.router import router as rebalance_router
from backend.features.risk_return.router import router as risk_return_router
from backend.features.sectors.router import router as sectors_router
from backend.features.simulation.router import router as simulation_router
from backend.features.subportfolios.router import router as subportfolios_router
from backend.features.tax.router import router as tax_router


def register_routes(app: FastAPI) -> None:
    app.include_router(health_router, responses=ERROR_RESPONSES)
    app.include_router(market_router, responses=ERROR_RESPONSES)
    app.include_router(operations_router, responses=ERROR_RESPONSES)
    app.include_router(imports_router, responses=ERROR_RESPONSES)
    app.include_router(income_router, responses=ERROR_RESPONSES)
    app.include_router(assets_router, responses=ERROR_RESPONSES)
    app.include_router(sectors_router, responses=ERROR_RESPONSES)
    app.include_router(classification_router, responses=ERROR_RESPONSES)
    app.include_router(subportfolios_router, responses=ERROR_RESPONSES)
    app.include_router(portfolio_router, responses=ERROR_RESPONSES)
    app.include_router(rebalance_router, responses=ERROR_RESPONSES)
    app.include_router(alert_router, responses=ERROR_RESPONSES)
    app.include_router(performance_router, responses=ERROR_RESPONSES)
    app.include_router(evolution_router, responses=ERROR_RESPONSES)
    app.include_router(risk_return_router, responses=ERROR_RESPONSES)
    app.include_router(fixed_income_router, responses=ERROR_RESPONSES)
    app.include_router(cash_router, responses=ERROR_RESPONSES)
    app.include_router(tax_router, responses=ERROR_RESPONSES)
    app.include_router(data_health_router, responses=ERROR_RESPONSES)
    app.include_router(simulation_router, responses=ERROR_RESPONSES)
    app.include_router(correlation_router, responses=ERROR_RESPONSES)
    app.include_router(backup_router, responses=ERROR_RESPONSES)
