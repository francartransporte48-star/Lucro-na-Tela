"""Módulo de cálculo de rentabilidade de corridas - Lucro na Tela."""

from dataclasses import dataclass


@dataclass
class ConfiguracaoMotorista:
    tipo_combustivel: str = "gasolina"  # "gasolina" ou "etanol"
    preco_combustivel: float = 5.89
    consumo_km_l: float = 11.5
    manutencao_diaria: float = 35.00
    meta_km_dia: float = 200.0
    taxa_app_percentual: float = 23.0
    meta_lucro_km: float = 1.50


@dataclass
class ResultadoCorrida:
    valor_bruto: float
    distancia_km: float
    desconto_app: float
    custo_combustivel: float
    custo_manutencao: float
    lucro_liquido: float
    lucro_por_km: float
    viavel: bool
    cor_indicador: str  # "verde" ou "vermelho"


def calcular_corrida(
    valor_bruto: float,
    distancia_km: float,
    config: ConfiguracaoMotorista,
) -> ResultadoCorrida:
    """Calcula o lucro líquido real e o indicador visual (verde/vermelho)."""
    if distancia_km <= 0:
        distancia_km = 0.1

    desconto_app = valor_bruto * (config.taxa_app_percentual / 100.0)
    custo_combustivel_km = config.preco_combustivel / max(config.consumo_km_l, 0.1)
    custo_combustivel = distancia_km * custo_combustivel_km

    custo_manutencao_km = config.manutencao_diaria / max(config.meta_km_dia, 1.0)
    custo_manutencao = distancia_km * custo_manutencao_km

    lucro_liquido = valor_bruto - desconto_app - custo_combustivel - custo_manutencao
    lucro_por_km = lucro_liquido / distancia_km

    viavel = lucro_liquido > 0 and lucro_por_km >= config.meta_lucro_km
    cor_indicador = "verde" if viavel else "vermelho"

    return ResultadoCorrida(
        valor_bruto=round(valor_bruto, 2),
        distancia_km=round(distancia_km, 2),
        desconto_app=round(desconto_app, 2),
        custo_combustivel=round(custo_combustivel, 2),
        custo_manutencao=round(custo_manutencao, 2),
        lucro_liquido=round(lucro_liquido, 2),
        lucro_por_km=round(lucro_por_km, 2),
        viavel=viavel,
        cor_indicador=cor_indicador,
    )
