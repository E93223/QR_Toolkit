
THEMES = {
    "Dark": {
        "bg": "#1E1E2E",
        "sidebar": "#181825",
        "card": "#313244",
        "input": "#45475A",
        "accent": "#00D4FF",
        "accent_active": "#89DCEB",
        "text": "#FFFFFF",
        "muted": "#A6ADC8",
        "secondary": "#CDD6F4",
        "border": "#45475A",
        "button_text": "#11111B",
        "success": "#A6E3A1",
        "error": "#F38BA8",
        "warning": "#F9E2AF"
    },

    "Light": {
        "bg": "#F4F6FA",
        "sidebar": "#E7EBF3",
        "card": "#FFFFFF",
        "input": "#FFFFFF",
        "accent": "#007FA8",
        "accent_active": "#009BCB",
        "text": "#202433",
        "muted": "#687386",
        "secondary": "#4B5568",
        "border": "#D5DBE5",
        "button_text": "#FFFFFF",
        "success": "#287A45",
        "error": "#C0394B",
        "warning": "#A66B00"
    }
}


def get_theme(theme_name="Dark"):
    """Return the selected theme color palette."""
    return THEMES.get(theme_name, THEMES["Dark"]).copy()
