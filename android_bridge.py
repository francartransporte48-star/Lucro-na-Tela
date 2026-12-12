"""Integração nativa Android (Permissões de Sobreposição e Acessibilidade)."""

try:
    from kivy.utils import platform
except Exception:
    platform = "unknown"


def is_android() -> bool:
    return platform == "android"


def abrir_permissao_sobreposicao() -> str:
    """Abre a tela do Android para autorizar sobreposição sobre outros apps."""
    if not is_android():
        return "Modo desktop: simulação de permissão de sobreposição."
    try:
        from jnius import autoclass

        PythonActivity = autoclass("org.kivy.android.PythonActivity")
        Settings = autoclass("android.provider.Settings")
        Uri = autoclass("android.net.Uri")
        Intent = autoclass("android.content.Intent")

        activity = PythonActivity.mActivity
        package_uri = Uri.parse("package:" + activity.getPackageName())
        intent = Intent(Settings.ACTION_MANAGE_OVERLAY_PERMISSION, package_uri)
        activity.startActivity(intent)
        return "Tela de sobreposição aberta."
    except Exception as exc:
        return f"Erro ao abrir sobreposição: {exc}"


def abrir_configuracoes_acessibilidade() -> str:
    """Abre as configurações de Acessibilidade do Android."""
    if not is_android():
        return "Modo desktop: simulação de acessibilidade."
    try:
        from jnius import autoclass

        PythonActivity = autoclass("org.kivy.android.PythonActivity")
        Settings = autoclass("android.provider.Settings")
        Intent = autoclass("android.content.Intent")

        activity = PythonActivity.mActivity
        intent = Intent(Settings.ACTION_ACCESSIBILITY_SETTINGS)
        activity.startActivity(intent)
        return "Configurações de acessibilidade abertas."
    except Exception as exc:
        return f"Erro ao abrir acessibilidade: {exc}"
