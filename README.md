# Vigília · site

- `privacidade.html` é a política de privacidade que as lojas pedem. Ela nasce em `docs/privacidade.html`, no repositório do jogo. Mude lá e copie para cá.
- `config.json` é o botão do analytics do aplicativo.
- `montar.py` e o workflow **Site** publicam as páginas a cada mudança na `main`.

## Preparar, uma vez

1. **Settings → Pages → Source:** GitHub Actions.
2. **Settings → Secrets and variables → Actions → New repository secret:** `POSTHOG_TOKEN`, com o *project token* do PostHog, que começa com `phc_`.
3. **Actions → Site → Run workflow.**

## Ligar e desligar

Abra `config.json`, toque no lápis, troque `false` por `true`, sem aspas, e salve em **Commit changes**. O workflow publica sozinho. O aplicativo lê o arquivo ao abrir, e o GitHub pode levar cerca de 10 minutos para entregar a versão nova.

O token não entra no repositório. Desligado, ele nem é publicado. Ligado, vai no `config.json` do site, porque o aplicativo precisa dele para enviar. Ele só envia eventos e não lê dados.
