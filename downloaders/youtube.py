import logging
from pathlib import Path

import yt_dlp

import config
from downloaders.errors import DownloadError

logger = logging.getLogger(__name__)

MAX_SHORT_SECONDS = 180  # Shorts podem ter até 3 minutos


def download_youtube(url: str) -> Path:
    """Baixa um YouTube Short e devolve o caminho do arquivo."""
    options = {
        "outtmpl": str(config.DOWNLOADS_DIR / "%(id)s.%(ext)s"),
        "format": "bv*[vcodec^=avc1][height<=720]+ba[ext=m4a]/b[ext=mp4]/b",
        "merge_output_format": "mp4",
        "noplaylist": True,
        "quiet": True,
        "max_filesize": config.MAX_FILE_SIZE_MB * 1024 * 1024,
    }

    try:
        with yt_dlp.YoutubeDL(options) as ydl:
            info = ydl.extract_info(url, download=False)  # só consulta

            duration = info.get("duration") or 0
            if duration > MAX_SHORT_SECONDS:
                raise DownloadError("Só aceito YouTube Shorts (vídeos de até 3 minutos).")

            ydl.download([url])  # agora baixa
            file_path = Path(ydl.prepare_filename(info))
    except yt_dlp.utils.DownloadError as e:
        logger.error("Falha no download do YouTube: %s", e)
        raise DownloadError(
            "Não consegui baixar esse vídeo. Ele pode ser privado ou ter sido removido."
        ) from e

    if not file_path.exists():
        raise DownloadError(
            f"O vídeo não foi baixado. Ele pode passar de {config.MAX_FILE_SIZE_MB} MB."
        )

    return file_path