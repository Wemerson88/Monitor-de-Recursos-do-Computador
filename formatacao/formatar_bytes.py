# Converte bytes para formato legível (KB, MB, GB)
def formatar_bytes(n):
    for unidade in ['B', 'KB', 'MB', 'GB']:
        if n < 1024:
            return f"{n:.1f} {unidade}"
        n /= 1024