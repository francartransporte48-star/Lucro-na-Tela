"""Validação offline de chaves de ativação de 6 caracteres."""

import hashlib

SALT_SECRETO = "LUCRO_NA_TELA_2026_OFFLINE"


def gerar_chave_valida(indice: int) -> str:
    """Gera uma chave determinística de 6 caracteres alfanuméricos."""
    raw = f"{SALT_SECRETO}:{indice}".encode("utf-8")
    digest = hashlib.sha256(raw).hexdigest().upper()
    base = digest[:4]
    check = hashlib.md5(base.encode("utf-8")).hexdigest().upper()[:2]
    return f"{base}{check}"


def validar_chave_offline(chave: str) -> bool:
    """Valida formato e dígito verificador da chave de 6 caracteres sem internet."""
    if not chave:
        return False
    limpa = chave.strip().upper().replace("-", "")
    if len(limpa) != 6 or not limpa.isalnum():
        return False
    base = limpa[:4]
    check_esperado = hashlib.md5(base.encode("utf-8")).hexdigest().upper()[:2]
    return limpa[4:] == check_esperado
