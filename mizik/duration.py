def format_duration(seconds):
    """Format the preview string from Mutagen seconds, including long tracks."""
    minutes, remainder = divmod(int(seconds), 60)
    return f"{minutes}:{remainder:02d}"
