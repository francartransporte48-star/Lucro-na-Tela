# Lucro na Tela — Projeto Android (APK)

Projeto completo e organizado para gerar o arquivo `.apk` nativo do aplicativo **Lucro na Tela** (cálculo de lucro líquido, R$/km, taxa de 23% do app, combustível, manutenção diária, barra flutuante verde/vermelha e ativação offline de 6 caracteres).


## Estrutura do Projeto
- `main.py` — Inicialização do app e controle de ativação.
- `src/interface.py` — Telas de ativação, configurações e barra flutuante (`BarraFlutuanteOverlay`).
- `src/calculator.py` — Motor de cálculo (lucro líquido, R$/km e indicador verde/vermelho).
- `src/activation.py` — Validação offline das chaves de 6 caracteres.
- `src/android_bridge.py` — Abertura das permissões nativas de Sobreposição e Acessibilidade no Android.
- `buildozer.spec` — Configuração pronta para empacotamento Android.
- `.github/workflows/build_apk.yml` — Compilação automática do `.apk` na nuvem pelo GitHub Actions.

## Chaves de Teste (Ativação Offline)
Qualquer uma das chaves abaixo desbloqueia o app imediatamente sem internet:
- `123A48`
- `52ED4D`
- `E7E88F`
- `EFA578`
- `1C5447`

## Como gerar o arquivo `.apk` direto pelo celular (sem precisar de PC)
1. Crie um repositório gratuito no **GitHub** e envie os arquivos deste ZIP.
2. Abra a aba **Actions** no repositório do GitHub.
3. Clique em **Gerar APK Android - Lucro na Tela** > **Run workflow**.
4. Ao finalizar (cerca de 8 a 12 minutos), baixe o arquivo **`LucroNaTela-APK`** na seção **Artifacts** da própria página e instale no seu celular Android.
