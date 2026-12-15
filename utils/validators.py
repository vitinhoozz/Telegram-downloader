import re
from urllib.parse import urlparse

URL_PATTERN = re.compile(r"https?://\S+")

SUPPORTED_PLATFORMS = {
    "tiktok": ["tiktok.com"],
    "instagram": ["instagram.com"],
    "youtube": ["youtube.com", "youtu.be"],
}

def extract_url(text: str) -> str | None:
    """Procura o primeiro link dentro de um texto."""
    match = URL_PATTERN.search(text)
    if match is None:
        return None
    return match.group(0).rstrip(".,;!?)")


def identify_platform(url: str) -> str | None:
    """Devolve 'tiktok', 'instagram', 'youtube' ou None se o domínio não for suportado."""
    try:
        host = urlparse(url).hostname
    except ValueError:
        return None

    if host is None:
        return None

    host = host.lower()
    for platform, domains in SUPPORTED_PLATFORMS.items():
        for domain in domains:
            if host == domain or host.endswith("." + domain):
                return platform
    return None

if __name__ == "__main__":
    testes = [
        "olha isso https://www.tiktok.com/@user/video/123!",
        "https://vm.tiktok.com/abc123/",
        "https://www.instagram.com/reel/xyz/",
        "https://www.youtube.com/shorts/abc123",
        "https://youtu.be/abc123",
        "https://m.youtube.com/shorts/abc123",
        "https://youtube.com.evil.com/shorts/abc123",
        "https://eviltiktok.com/video",
        "https://evil.com/?x=tiktok.com",
        "https://vimeo.com/123",
        "sem link nenhum",
    ]
    for texto in testes:
        url = extract_url(texto)
        plataforma = identify_platform(url) if url else None
        print(f"{texto!r} -> url={url!r}, plataforma={plataforma!r}")