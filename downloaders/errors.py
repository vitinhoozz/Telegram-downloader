class DownloadError(Exception):
    """Falha ao baixar um vídeo (privado, removido, grande demais, etc.)."""