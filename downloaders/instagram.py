import logging
from pathlib import Path

import yt_dlp

import config
from downloaders.errors import DownloadError

logger = logging.getLogger(__name__)


def download_instagram(url: str) -> Path:
    """Baixa um vídeo do Instagram e devolve o caminho do arquivo."""
    options = {
        "outtmpl": str(config.DOWNLOADS_DIR / "%(id)s.%(ext)s"),
        "format": "mp4/best",
        "noplaylist": True,
        "quiet": True,
        "max_filesize": config.MAX_FILE_SIZE_MB * 1024 * 1024,
    }

    try:
        with yt_dlp.YoutubeDL(options) as ydl:
            info = ydl.extract_info(url, download=True)
            file_path = Path(ydl.prepare_filename(info))
    except yt_dlp.utils.DownloadError as e:
        logger.error("Falha no download do Instagram: %s", e)
        raise DownloadError(
            "Não consegui baixar esse vídeo. Ele pode ser privado ou ter sido removido."
        ) from e

    if not file_path.exists():
        raise DownloadError(
            f"O vídeo não foi baixado. Ele pode passar de {config.MAX_FILE_SIZE_MB} MB."
        )

    return file_path