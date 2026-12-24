# Vigília · site

- `privacidade.html` é a política de privacidade que as lojas pedem. Ela nasce em `docs/privacidade.html`, no repositório do jogo. Mude lá e copie para cá.
- `config.json` é o botão do analytics do aplicativo.

## Ligar e desligar

Abra `config.json`, toque no lápis, troque o valor e salve em **Commit changes**.

```json
{ "analytics": true, "token": "phc_...", "url": "https://eu.i.posthog.com/batch/" }
```

- `true`, sem aspas, liga. `false` desliga.
- `token` é o *project token* do PostHog. Ele só envia eventos e pode ficar público. Nunca ponha aqui uma *personal API key*, que começa com `phx_`.
- O aplicativo lê o arquivo ao abrir. O GitHub pode levar cerca de 10 minutos para entregar a versão nova.
