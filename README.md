# Telegram Video Downloader

**Status:** Projeto em andamento.

Bot do Telegram que baixa vídeos a partir de links do TikTok, Instagram e YouTube e os envia de volta na conversa.

## Requisitos

- Python 3.10 ou superior
- [Deno](https://deno.com/), necessário para baixar vídeos do YouTube com `yt-dlp`. No Windows, instale com `winget install DenoLand.Deno`.
- FFmpeg, opcional, para juntar faixas separadas de vídeo e áudio. No Windows, instale com `winget install ffmpeg`.
- Um bot do Telegram e o token fornecido pelo [@BotFather](https://t.me/BotFather)

O `requirements.txt` instala os pacotes Python do projeto. Deno e FFmpeg são programas externos e precisam ser instalados separadamente.

## Instalação

No PowerShell, entre na pasta do projeto e crie um ambiente virtual:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Crie um arquivo `.env` na pasta do projeto e adicione o token do bot:

```env
TELEGRAM_TOKEN=seu_token_aqui
```

Não publique nem compartilhe esse arquivo. Ele já está excluído do Git pelo `.gitignore`.

## Executar

```powershell
python bot.py
```

No Telegram, abra a conversa com o bot, envie `/start` e depois compartilhe um link compatível.

## Plataformas suportadas

- TikTok
- Instagram
- YouTube

O tamanho máximo configurado para cada vídeo é 50 MB. A disponibilidade dos vídeos também depende das regras e limitações de cada plataforma.

## Estrutura

- `bot.py`: inicialização do bot e tratamento das mensagens.
- `downloaders/`: download dos vídeos de cada plataforma.
- `utils/validators.py`: extração e validação dos links.
- `config.py`: configuração do token, da pasta de downloads e do limite de tamanho.
